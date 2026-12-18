import time

led = "/sys/class/leds/ACT/brightness"
beat = 0.3  # seconds per beat; smaller = faster song

def blink(beats):
    with open(led, "w") as f:
        f.write("1")
    time.sleep(beat * beats * 0.8)   # light on for most of the note
    with open(led, "w") as f:
        f.write("0")
    time.sleep(beat * beats * 0.2)   # short gap so notes don't blur together

# How long each note is, in beats
chorus_1 = [1, 1, 2,   1, 1, 2,   1, 1, 1.5, 0.5,   4]
chorus_2 = [1, 1, 1.5, 0.5,   1, 1, 1, 0.5, 0.5,   1, 1, 1, 1,   2, 2]
chorus_3 = [1, 1, 1, 1,   1, 1, 1, 0.5, 0.5,   1, 1, 1, 1,   4]

song = chorus_1 + chorus_2 + chorus_1 + chorus_3

# Take control of the LED, play the song, then hand it back
with open("/sys/class/leds/ACT/trigger", "w") as f:
    f.write("none")

for note in song:
    blink(note)

with open("/sys/class/leds/ACT/trigger", "w") as f:
    f.write("mmc0")

print("🔔 Jingle all the way!")
