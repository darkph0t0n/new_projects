from flask import Flask, render_template
from car import forward, backward, left, right, stop
app = Flask(__name__)

@app.route("/")
def home():
    return render_template("index.html")

@app.route("/forward")
def drive_forward():
    forward()
    return "ok"
@app.route("/backward")
def drive_backward():
    backward()
    return "ok"

@app.route("/left")
def drive_left():
    left()
    return "ok"

@app.route("/right")
def drive_right():
    right()
    return "ok"

@app.route("/stop")
def drive_stop():
    stop()
    return "ok"
app.run(host="0.0.0.0", port=5000)

