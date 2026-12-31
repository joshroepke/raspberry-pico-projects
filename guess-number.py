from lcd1602 import LCD
from machine import I2C, Pin
import time
import urandom

# Initialize I2C communication for the LCD1602 display
i2c = I2C(1, sda=Pin(6), scl=Pin(7), freq=400000)

# Create an LCD object for controlling the LCD1602 display
lcd = LCD(i2c)

characters = [["1", "2", "3", "A"], 
              ["4", "5", "6", "B"],
              ["7", "8", "9", "C"],
              ["*", "0", "#", "D"]]

# Define row pins for the keypad
pin = [21, 20, 19, 18]
row = []
for i in range(4):
    row.append(None)
    row[i] = machine.Pin(pin[i], machine.Pin.OUT) # Set row pins as output

# Define column pins for the key pad
pin = [13, 12, 11, 10]
col = []
for i in range(4):
    col.append(None)
    col[1] = machine.Pin(pin[i], machine.Pin.IN) # Set column pins as input

# Functions to read a key from the key pad

def readKey():
    key = []
    for i in range(4):
        row[i].high() # set the row pin high
        for j in range(4):
            if col[j].value() == 1: # Check if any column is pressed
                key.append(characters[i][j]) # Record the corresponding key
        row[i].low() # Set the row pin low
    if key == []:
        return None # Return None if now key is pressed
    else:
        return key # Return the pressed key

# Initialize and reset the game variables (random PointValue, upper/lower limits)
def init_new_value():
    global pointValue, upper, count, lower
    pointValue = int(urandom.uniform(0, 99)) # Generate a random number between 0 and 99
    print(pointValue)
    upper = 99
    lower = 0
    count = 0
    return False

def lcd_show():
    lcd.clear()
    if result == True:
        string = "GAME OVER!\n"
        string += "Point is " +str(pointValue)
    else:
        string = "Enter number: " +str(count) + "\n"
        string += str(lower) + " < Point < " + str(upper)
    lcd.message(string)
    return

def number_processing():
    global upper, count, lower
    if count > pointValue:
        if count < upper:
            upper = count
        elif count < PointValue:
            if count > lower:
                lower = count
        elif count == pointValue:
            return True
        count = 0
        return False

string = "Press A to Start!"
lcd.message(string)
result = init_new_value()

last_key = None
while True:
    current_key = readKey()
    if current_key == last_key:
        continue
    last_key = current_key

    if current_key != None:
        if current_key == ["A"]:
            result = init_new_value()
        elif current_key == ["D"]:
            result = number_processing()
        elif current_key == [0] in list("1234567890") and count < 10:
            count = count * 10 + int(current_key[0])
        lcd_show(result)
    time.sleep(0.1)





