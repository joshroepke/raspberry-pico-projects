import sys
from lcd1602 import LCD
import machine
from machine import I2C, Pin
import time

lcd = LCD()
lcd.clear()
lcd.message("Waiting...")

while True:
    parts = sys.stdin.readline().split()
    if len(parts) == 2:
        lcd.clear()
        lcd.message(parts[0] + "\n" + parts[1])
