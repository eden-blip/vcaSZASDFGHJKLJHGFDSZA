# SIMPLE SPACE SHOOTER GAME
# Works with only Python standard library
# Mac / Windows / Linux

import turtle
import random

# -----------------------------
# SCREEN SETUP
# -----------------------------
screen = turtle.Screen()
screen.title("Space Shooter")
screen.bgcolor("black")
screen.setup(width=800, height=600)

# Turn off automatic updates
screen.tracer(0)

# -----------------------------
# PLAYER
# -----------------------------
player = turtle.Turtle()
player.shape("triangle")
player.color("cyan")
player.penup()
player.setheading(90)
player.goto(0, -250)

player_speed = 20

# -----------------------------
# BULLET
# -----------------------------
bullet = turtle.Turtle()
bullet.shape("square")
bullet.color("yellow")
bullet.shapesize(stretch_wid=0.3, stretch_len=1)
bullet.penup()
bullet.hideturtle()

bullet_speed = 40
bullet_state = "ready"

# -----------------------------
# ENEMIES
# -----------------------------
enemies = []

for i in range(5):
    enemy = turtle.Turtle()
    enemy.shape("circle")
    enemy.color("red")
    enemy.penup()

    x = random.randint(-350, 350)
    y = random.randint(100, 250)

    enemy.goto(x, y)

    enemies.append(enemy)

enemy_speed = 2

# -----------------------------
# SCORE
# -----------------------------
score = 0

score_pen = turtle.Turtle()
score_pen.hideturtle()
score_pen.color("white")
score_pen.penup()
score_pen.goto(-380, 260)

def update_score():
    score_pen.clear()
    score_pen.write(f"Score: {score}", font=("Arial", 16, "normal"))

update_score()

# -----------------------------
# MOVEMENT
# -----------------------------
def move_left():
    x = player.xcor()
    x -= player_speed

    if x < -370:
        x = -370

    player.setx(x)

def move_right():
    x = player.xcor()
    x += player_speed

    if x > 370:
        x = 370

    player.setx(x)

def fire_bullet():
    global bullet_state

    if bullet_state == "ready":
        bullet_state = "fire"

        bullet.goto(player.xcor(), player.ycor() + 10)
        bullet.showturtle()

# Keyboard controls
screen.listen()
screen.onkeypress(move_left, "Left")
screen.onkeypress(move_right, "Right")
screen.onkeypress(fire_bullet, "space")

# -----------------------------
# COLLISION
# -----------------------------
def is_collision(t1, t2):
    distance = t1.distance(t2)
    return distance < 20

# -----------------------------
# GAME LOOP
# -----------------------------
while True:

    screen.update()

    # Move enemies
    for enemy in enemies:

        x = enemy.xcor()
        x += enemy_speed
        enemy.setx(x)

        # Move enemy down and reverse
        if enemy.xcor() > 380:
            enemy_speed *= -1

            for e in enemies:
                y = e.ycor()
                y -= 40
                e.sety(y)

        if enemy.xcor() < -380:
            enemy_speed *= -1

            for e in enemies:
                y = e.ycor()
                y -= 40
                e.sety(y)

        # Collision with bullet
        if is_collision(bullet, enemy):

            bullet.hideturtle()
            bullet_state = "ready"
            bullet.goto(0, -400)

            x = random.randint(-350, 350)
            y = random.randint(100, 250)
            enemy.goto(x, y)

            score += 10
            update_score()

        # Collision with player
        if is_collision(player, enemy):

            player.hideturtle()
            enemy.hideturtle()

            game_over = turtle.Turtle()
            game_over.color("white")
            game_over.write(
                "GAME OVER",
                align="center",
                font=("Arial", 30, "bold")
            )

            while True:
                screen.update()

    # Move bullet
    if bullet_state == "fire":

        y = bullet.ycor()
        y += bullet_speed
        bullet.sety(y)

        # Reset bullet
        if bullet.ycor() > 300:
            bullet.hideturtle()
            bullet_state = "ready"