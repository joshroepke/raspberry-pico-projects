import os, re, subprocess
import serial

LOG = os.path.expanduser("~/minecraft/logs/latest.log")
pico = serial.Serial("/dev/ttyACM0", 115200)
tail = subprocess.Popen(["tail", "-n0", "-F", LOG],
                        stdout=subprocess.PIPE, text=True, errors="replace")

for line in tail.stdout:
    m = re.search(r"INFO\]: (\.?\w+) (joined|left) the game$", line.strip())
    if m:
        pico.write(f"{m[1]} {m[2]}\n".encode())
        print(m[1],m[2])
