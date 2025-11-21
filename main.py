from turtle import Screen
import time
from paddle import Paddle
from ball import Ball
from scoreboard import Scoreboard

# right paddle
right_paddle = Paddle((350, 0))
# left paddle
left_paddle = Paddle((-350, 0))

ball = Ball()
#create the screen
screen = Screen()
screen.bgcolor("black")
screen.setup(width=800, height=600)
screen.title("Pong")
screen.tracer(0)



screen.listen()
screen.onkey(right_paddle.go_up, "Up")
screen.onkey(right_paddle.go_down, "Down")
screen.onkey(left_paddle.go_up, "w")
screen.onkey(left_paddle.go_down, "s")
scoreboard = Scoreboard()

scoreboard.right_point()
scoreboard.left_point()



game_is_on = True
while game_is_on:
    time.sleep(0.05)
    screen.update()
    ball.move()

    # Detect Collision with top/bottom wall
    if ball.ycor() > 280 or ball.ycor() < -280:
        ball.bounce_y()
    # Detect Collision with paddle
    if (ball.distance(right_paddle) < 50 and ball.xcor() > 320) or \
            (ball.distance(left_paddle) < 50 and ball.xcor() < -320):
        ball.bounce_x()
        ball.move_speed *= 0.9

# Detect Collision with wall
    if ball.xcor() > 380:
        ball.reset_position()
        # ball.setposition(0, 0)
        scoreboard.left_point()
    elif ball.xcor() < -380:
        ball.reset_position()
        # ball.setposition(0, 0)
        scoreboard.right_point()

    if scoreboard.right_score == 10:
        game_is_on = False
        scoreboard.game_over("Right Player")
    elif scoreboard.left_score == 10:
        game_is_on = False
        scoreboard.game_over("Left Player")






screen.exitonclick()
