import time
from datetime import datetime
import os

def set_alarm(alarm_time):
    print(f"Alarm set for {alarm_time}")
    
    while True:
        current_time = datetime.now().strftime("%H:%M:%S")
        print(f"Current Time: {current_time}", end="\r")
        
        if current_time == alarm_time:
            print("\n⏰ Wake up! Alarm ringing!")
            
            # Play sound (Windows)
            for i in range(5):
                os.system("start alarm.wav")  # replace with your sound file
                time.sleep(1)
            break
        
        time.sleep(1)

# Take input from user
alarm_time = input("Enter alarm time (HH:MM:SS): ")
set_alarm(alarm_time)
