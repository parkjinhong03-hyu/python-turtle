
import turtle
import random
import os


# 게임 화면 설정
screen = turtle.Screen()
screen.title("Save the Turtle!")
screen.setup(800, 600)
screen.bgcolor("black")
screen.tracer(0)

# 플레이어 생성
player = turtle.Turtle()
player.shape("triangle")
player.color("cyan")
player.penup()
player.setheading(90)
player.goto(0, -250)
player.hideturtle()

# 행성 생성
asteroids = []

for i in range(5):
    asteroid = turtle.Turtle()
    asteroid.shape("circle")
    asteroid.color("gray")
    asteroid.penup()
    asteroid.goto(
        random.randint(-380, 380),
        random.randint(100, 500)
    )
    asteroid.hideturtle()
    asteroids.append(asteroid)

# 거북이 생성
bonus = turtle.Turtle()
bonus.shape("turtle")
bonus.color("lime")
bonus.penup()
bonus.shapesize(1.5)
bonus.setheading(90)
bonus.goto(
    random.randint(-380, 380),
    random.randint(300, 500)
)
bonus.hideturtle()

# 게임 변수
score = 0
speed = 4

# 점수판 생성
pen = turtle.Turtle()
pen.hideturtle()
pen.penup()
pen.color("white")
pen.goto(0, 260)

# 시작 화면 생성
intro = turtle.Turtle()
intro.hideturtle()
intro.penup()
intro.color("white")
intro.goto(0, 30)

intro.write(
    "행성을 피하고\n거북이를 구해라!",
    align="center",
    font=("NanumGothic", 40, "bold")
)

intro.goto(0, -100)
intro.color("lime")
intro.write(
    "SAVE THE TURTLE!",
    align="center",
    font=("Arial", 24, "bold")
)

# 플레이어 이동
def move_left():
    player.setx(max(-380, player.xcor() - 25))


def move_right():
    player.setx(min(380, player.xcor() + 25))


# 점수판 갱신
def update_score():
    pen.clear()
    pen.write(
        f"Score: {score}",
        align="center",
        font=("Arial", 20, "bold")
    )


# 거북이 위치 초기화
def reset_bonus():
    bonus.goto(
        random.randint(-380, 380),
        random.randint(300, 600)
    )


# 게임 반복
def game_loop():
    global score, speed

    # 시간이 지날수록 난이도 증가
    speed = min(15, speed + 0.002)

    # 거북이 이동
    bonus.sety(bonus.ycor() - 3)

    # 거북이 구조 성공
    if player.distance(bonus) < 25:
        score += 50
        update_score()
        reset_bonus()

    # 거북이를 놓친 경우
    if bonus.ycor() < -310:
        reset_bonus()

    # 행성 이동
    for asteroid in asteroids:
        asteroid.sety(asteroid.ycor() - speed)

        # 화면 밖으로 나가면 다시 생성
        if asteroid.ycor() < -310:
            asteroid.goto(
                random.randint(-380, 380),
                random.randint(300, 500)
            )

        # 행성 충돌
        if player.distance(asteroid) < 20:
            screen.onkeypress(None, "Left")
            screen.onkeypress(None, "Right")

            intro.color("red")
            intro.goto(0, 0)
            intro.write(
                "GAME OVER",
                align="center",
                font=("Arial", 50, "bold")
            )

            intro.goto(0, -50)
            intro.color("white")
            intro.write(
                f"구한 거북이: {score // 50}마리",
                align="center",
                font=("NanumGothic", 20, "bold")
            )

            screen.update()
            return

    screen.update()
    screen.ontimer(game_loop, 20)


# 게임 시작
def start_game():
    intro.clear()

    player.showturtle()
    bonus.showturtle()

    for asteroid in asteroids:
        asteroid.showturtle()

    update_score()

    screen.listen()
    screen.onkeypress(move_left, "Left")
    screen.onkeypress(move_right, "Right")

    game_loop()


# 3초 후 게임 시작
screen.update()
screen.ontimer(start_game, 3000)
screen.mainloop()
