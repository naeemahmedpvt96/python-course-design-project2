from turtle import *


def my_goto(x, y):
    penup()
    goto(x, y)
    pendown()


def circle_at(x, y, r, color):
    my_goto(x, y - r)
    setheading(0)
    fillcolor(color)
    begin_fill()
    circle(r)
    end_fill()


def thick_line(points, width, color):
    for c, w in (("#1b4d2b", width + 8), (color, width)):  # age border, pore rong
        pencolor(c)
        pensize(w)
        my_goto(*points[0])
        for p in points[1:]:
            goto(*p)
    pencolor("black")
    pensize(3)


def body():
    thick_line([(-50, 0), (-130, 0), (-130, 80)], 40, "#4caf50")  # bam haat
    thick_line([(50, -30), (130, -30), (130, 50)], 40, "#4caf50")  # dan haat
    thick_line([(0, -130), (0, 120)], 140, "#4caf50")             # shorir


def thorns():
    for x, y in [(-40, 130), (35, 145), (-45, -50), (40, -75), (0, -110)]:
        for angle in (60, 90, 120):
            my_goto(x, y)
            setheading(angle)
            forward(14)


def face():
    for x in (-27, 27):
        circle_at(x, 60, 20, "white")        # chokh
        circle_at(x + 3, 58, 9, "black")     # moni
        circle_at(x + 6, 62, 3, "white")     # chokher jhilik
    my_goto(-28, 15)
    setheading(-60)
    circle(32, 120)                          # hashi


def cap():
    fillcolor("#e53935")
    begin_fill()
    my_goto(55, 165)
    setheading(90)
    circle(55, 180)                          # ordhek gol tupi
    goto(55, 165)
    end_fill()
    circle_at(0, 228, 12, "#ffd600")         # tupir bol


def pot():
    fillcolor("#d2793b")
    begin_fill()
    my_goto(-100, -130)
    for p in [(100, -130), (70, -240), (-70, -240), (-100, -130)]:
        goto(*p)
    end_fill()


def kantu():
    body()
    thorns()
    face()
    cap()
    pot()
    my_goto(0, -285)
    write("Kantu", align="center", font=("Arial", 24, "bold"))


if __name__ == "__main__":
    setup(700, 700)
    speed(8)
    pensize(3)
    kantu()
    hideturtle()
    done()
