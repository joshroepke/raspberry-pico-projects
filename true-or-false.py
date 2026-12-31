from lcd1602 import LCD
import machine
from machine import I2C, Pin
import time

# Initialize I2C communication and LCD
i2c = I2C(1, sda=Pin(6), scl=Pin(7), freq=400000)
lcd = LCD(i2c)

# Keypad setup
characters = [["1", "2", "3", "A"], 
              ["4", "5", "6", "B"],
              ["7", "8", "9", "C"],
              ["*", "0", "#", "D"]]

row_pins = [21, 20, 19, 18]
col_pins = [13, 12, 11, 10]

row = [Pin(pin, Pin.OUT) for pin in row_pins]
col = [Pin(pin, Pin.IN, Pin.PULL_DOWN) for pin in col_pins]

# Quiz data
quiz = [{"question": "Edmonton is the Capital of Alberta?", "answer": "A", "feedback": "Correct!"},
        {"question": "Population of Alberta is 10 Million people?", "answer": "B", "feedback": "Correct!" },
        {"question": "Alberta enters confederation in 1867?", "answer": "A", "feedback": "Correct!" }]

# Functions
def readKey():
    for i in range(4):
        row[i].high()
        for j in range(4):
            if col[j].value() == 1:
                row[i].low()
                return characters[i][j]
            row[i].low()
        return None

def display_question(question):
    lcd.clear()
    if len(question) <= 16:
        # IF the question fits in one line
        lcd.message(question)
    else:
        # If the question is longer, split into two lines
        lcd.message(question[:16]) # First line
        lcd.message("\n") # Move to the second line
        lcd.message(question[16:32]) # Second line

def play_quiz():
    for q in quiz:
        lcd.clear()
        display_question(q["question"]) # Display the question
        user_answer = None

        while user_answer is None:
            user_answer = readKey()
            if user_answer in ["A", "B"]:
                lcd.clear()
                if user_answer == q["answer"]:
                    lcd.message(q["feedback"])
                else:
                    lcd.message("Wrong! Try next.")
                time.sleep(2) # Pause to show feedback
                break

# Main Game Loop
lcd.clear()
lcd.message("Press A to start")
while True:
    key = readKey()
    if key == "A":
        play_quiz()
        lcd.clear()
        lcd.message("Game Over!")
        break
    time.sleep(0.1)

