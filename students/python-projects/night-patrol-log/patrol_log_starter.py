# ASSIGNMENT: Night Patrol Log
# Replace every ___ and follow every TODO. Then press Run.

import turtle
import time

# ----- STEP 1: The screen -----
screen = turtle.Screen()
screen.setup(width=600, height=600)
# TODO 1: background colour "darkslategray", window title "Patrol Log"
screen.bgcolor(___)
screen.title(___)

# ----- STEP 2: The heading pen -----
head = turtle.Turtle()
head.hideturtle()
head.penup()
# TODO 2: colour "white", go to (0, 230), write "NIGHT PATROL LOG"
head.color(___)
head.goto(___, ___)
head.write(___, align="center", font=("Arial", 28, "bold"))

# TODO 3: show today's date, like "Saturday, 19 December 2026"
head.color("yellow")
head.goto(0, 190)
today = time.strftime(___)
head.write(today, align="center", font=("Arial", 18, "normal"))

# ----- STEP 3: The log pen -----
# TODO 4: hide the pen, lift it up, colour it "lightgreen"
log = turtle.Turtle()
___
___
___

# ----- STEP 4: The patrol (6 rounds) -----
for tick in range(6):
    time.sleep(2)

    # TODO 5: the time, like "08:15:02 PM"
    check_time = time.strftime(___)

    # TODO 6: go 45 steps lower every round
    y = 120 - tick * ___

    # TODO 7: move the log pen to (0, y)
    log.goto(___, ___)

    round_number = str(tick + 1)

    # TODO 8: finish the line. Do NOT use clear()!
    log.write("Round " + round_number + " checked at " + ___,
              align="center", font=("Arial", 20, "normal"))

# ----- STEP 5: The finish -----
# TODO 9: the time WITHOUT seconds, like "08:15 PM", in "orange"
finish_time = time.strftime(___)
head.color(___)
head.goto(0, -190)
head.write("Patrol finished at " + finish_time + ". All safe!",
           align="center", font=("Arial", 20, "bold"))

screen.mainloop()
