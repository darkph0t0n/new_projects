from threading import Timer

from flask import Flask, render_template
from gpiozero import CPUTemperature

from car import forward, backward, left, right, stop

app = Flask(__name__)
cpu = CPUTemperature()

direction = "stopped"  # what the car is doing right now
safety = None          # the countdown that stops the car


def halt():
    global direction
    stop()
    direction = "stopped"


def keep_going():
    global safety
    if safety:
        safety.cancel()          # cancel the old countdown
    safety = Timer(0.6, halt)    # stop the car in 0.6 seconds...
    safety.start()               # ...unless we get called again


@app.route("/")
def home():
    return render_template("index.html")


@app.route("/forward")
def drive_forward():
    global direction
    forward()
    direction = "forward"
    keep_going()
    return "ok"


@app.route("/backward")
def drive_backward():
    global direction
    backward()
    direction = "backward"
    keep_going()
    return "ok"


@app.route("/left")
def drive_left():
    global direction
    left()
    direction = "left"
    keep_going()
    return "ok"


@app.route("/right")
def drive_right():
    global direction
    right()
    direction = "right"
    keep_going()
    return "ok"


@app.route("/stop")
def drive_stop():
    halt()
    return "ok"


@app.route("/status")
def status():
    return {"temperature": round(cpu.temperature, 1), "direction": direction}


app.run(host="0.0.0.0", port=5000)