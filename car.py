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