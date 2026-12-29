from flask import Flask, render_template
from car import forward, backward, left, right, stop
from threading import Timer

safety = None

def keep_going():
    global safety
    if safety:
        safety.cancel()             # cancel the old countdown
    safety = Timer(0.6, stop)       # stop the car in 0.6 seconds...
    safety.start()                  # ...unless we get called again

app = Flask(__name__)

@app.route("/")
def home():
    return render_template("index.html")

@app.route("/forward")
def drive_forward():
    forward()
    keep_going()
    return "ok"
@app.route("/backward")
def drive_backward():
    backward()
    keep_going()
    return "ok"

@app.route("/left")
def drive_left():
    left()
    keep_going()
    return "ok"

@app.route("/right")
def drive_right():
    right()
    keep_going()
    return "ok"

@app.route("/stop")
def drive_stop():
    stop()
    return "ok"
app.run(host="0.0.0.0", port=5000)

