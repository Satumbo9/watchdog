import mss 
import mss.tools
from datetime import datetime
from pathlib import Path
import time

"""
Captures screenshots every 10 seconds and uploads them 
to an AWS S3 bucket for secure storage and later review.

EDUCATIONAL PURPOSE: Demonstrates automated screen 
monitoring and cloud storage integration for transparent,
consent-based parental supervision.
"""

INTERVAL = 0.1 * 60 # Takes screenshot on every 10 seconds 
OUTPUT_DIR = Path('screenshots') # Name of the folder 
OUTPUT_DIR.mkdir(exist_ok=True) # Creates a new folder and ignore if it already exists
date_format = datetime.now().strftime("%Y-%m-%d_%H-%M-%S") # date format to combine with filename 


try:
    with mss.MSS() as sct: 
        
        # Capture the entire screen 

        next_run = time.time() #next run -> schedule
        while True: 
            time_stamp = datetime.now()
            filename = OUTPUT_DIR / f"screenshot_{time_stamp}.png"

            # Taking screenshots
            screenshot = sct.grab(sct.monitors[1])
            mss.tools.to_png(screenshot.rgb, screenshot.size, output=(filename))
            
            next_run += INTERVAL # scheduling 

            print(f"Saved {filename}")
            time.sleep(max(0, next_run - time.time()))

except KeyboardInterrupt as e:
    print(f"{e}: WatchDog stopped by user")
finally: 
    print("DONE!!!")