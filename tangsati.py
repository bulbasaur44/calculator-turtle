import turtle
import time

screen = turtle.Screen()
screen.setup(width=1000, height=500)
screen.title("Attention")
screen.bgcolor("#180A0A")

t = turtle.Turtle()
t.hideturtle()
t.penup()

# Text settings
t.color("#E1844F")

# First word
t.goto(0, 0)

t.write(
    "You just want Attention",
    align="center",
    font=("Georgia", 50, "italic")
)

time.sleep(3)

# Clear the first word
t.clear()

# Second word
t.goto(0, 0)

t.write(
    "You don't want my heart",
    align="center",
    font=("Georgia", 50, "italic")
)

time.sleep(3)

t.clear()

# Third word 

t.goto(0, 0)

t.write(
    "Maybe you just hate the thought" "\n" "of me with someone new",
    align="center",
    font=("Georgia", 40, "italic")
)

time.sleep(3)

t.clear()

# fourth word 

t.goto(0, 0)

t.write(
    "Yeah! You just want attention",
    align="center",
    font=("Georgia", 50, "italic")
)

time.sleep(3)

t.clear()

# fifth word

t.goto(0, 0)

t.write(
    "I knew from the start",
    align="center",
    font=("Georgia", 50, "italic")
)

time.sleep(3)

t.clear()

#sixth word 

t.goto(0, 0)

t.write(
    "You're just makin' sure I'm never" "\n" "gettin' over you, oh",
    align="center",
    font=("Georgia", 40, "italic")
)

time.sleep(3)

t.clear()

turtle.done()