import math
import random
import sys
import turtle


def koch_curve(t, order, size):
    if order == 0:
        t.forward(size)
    else:
        for angle in [60, -120, 60, 0]:
            koch_curve(t, order - 1, size / 3)
            t.left(angle)


def draw_configured(t, window, size):
    window.bgcolor((.5, .8, .9))

    depth = window.numinput('Рівень рекурсії', 'Введіть бажаний рівень рекурсії (1-6)', 2, 1, 6)
    order = int(depth)

    t.speed(0)
    t.penup()
    t.goto(-size / 2, 0)
    t.pendown()
    t.width(1)

    t.begin_fill()
    t.fillcolor('#00ffea')

    t.left(60)
    koch_curve(t, order, size)
    t.left(-120)
    koch_curve(t, order, size)
    t.left(-120)
    koch_curve(t, order, size)

    t.end_fill()


def onclick(t, window, size):
    window.clearscreen()
    t.reset()

    window.onclick(lambda x, y: onclick(t, window, size))
    draw_configured(t, window, size)


def draw_koch_curve(size=300):
    window = turtle.Screen()

    screen_width = window.getcanvas().winfo_screenwidth()
    screen_height = window.getcanvas().winfo_screenheight()

    window.setup(width=int(screen_width * 0.8), height=int(screen_height * 0.8))

    t = turtle.Turtle()

    window.onclick(lambda x, y: (
        random.seed(x + y),
        onclick(t, window, size)
    ))
    draw_configured(t, window, size)

    window.mainloop()


def main() -> int:
    try:
        draw_koch_curve()
    except Exception as exc:  # на випадок середовищ без графіки
        print(f"Сталася помилка під час малювання: {exc}", file=sys.stderr)
        return 1

    return 0


if __name__ == "__main__":
    sys.exit(main())
