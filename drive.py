from gpiozero import Motor
from time import sleep

# pin numbers on the Pi
side1 = Motor(forward=17, backward=27)
side2 = Motor(forward=23, backward=22)

def pause():
    stop()
    sleep(0.5)
def forward():
    pause()
    side1.forward()
    side2.forward()


def backward():
    pause()
    side1.backward()
    side2.backward()


def left():
    pause()
    side1.forward()
    side2.backward()


def right():
    pause()
    side1.backward()
    side2.forward()


def stop():
    side1.stop()
    side2.stop()


while True:
    key = input("Move: ")

    if key == "w":
        forward()
    elif key == "s":
        backward()
    elif key == "a":
        left()
    elif key == "d":
        right()
    elif key == "x":
        stop()

    elif key == "q":
        stop()
        break
    else:
        print("Estupido")
