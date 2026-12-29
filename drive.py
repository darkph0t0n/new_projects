import curses
from time import sleep

from gpiozero import Motor

# pin numbers on the Pi
side1 = Motor(forward=17, backward=27)
side2 = Motor(forward=22, backward=23)


def stop():
    side1.stop()
    side2.stop()


def pause():
    stop()
    sleep(0.5)


def forward():
    side1.forward()
    side2.forward()


def backward():
    side1.backward()
    side2.backward()


def left():
    side1.forward()
    side2.backward()


def right():
    side1.backward()
    side2.forward()


# which key runs which function
moves = {
    curses.KEY_UP: forward,
    curses.KEY_DOWN: backward,
    curses.KEY_LEFT: left,
    curses.KEY_RIGHT: right,
}


def main(screen):
    screen.timeout(600)  # wait at most 0.6 seconds for a key
    screen.addstr(0, 0, "Hold an arrow to drive. Space = stop, q = quit")
    last_key = None  # the arrow we are driving with right now

    while True:
        key = screen.getch()

        if key == ord("q"):
            break
        elif key == -1 or key == ord(" "):  # key released, or space
            stop()
            last_key = None
        elif key in moves and key != last_key:  # a new arrow
            if last_key is not None:  # already moving, so rest first
                pause()
            moves[key]()
            last_key = key


try:
    curses.wrapper(main)
finally:
    stop()  # always stop, even after an error or Ctrl + C