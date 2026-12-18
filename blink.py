import time

led = "/sys/class/leds/ACT/brightness"

for i in range(10):
    with open(led, "w") as f:
        f.write("1")
    time.sleep(0.5)
    with open(led, "w") as f:
        f.write("0")
    time.sleep(0.5)

print("Done blinking!")
