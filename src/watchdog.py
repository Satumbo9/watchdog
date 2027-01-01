import time
from datetime import datetime
from pathlib import Path
import os
import mss
import mss.tools
from util.s3_backup import upload_bytes

"""
Captures screenshots every 10 seconds and uploads them
to an AWS S3 bucket for secure storage and later review.

EDUCATIONAL PURPOSE: Demonstrates automated screen
monitoring and cloud storage integration for transparent,
consent-based parental supervision.
"""

INTERVAL = 10  # seconds between screenshots
OUTPUT_DIR = Path("screenshots")
OUTPUT_DIR.mkdir(exist_ok=True)
KEEP_LOCAL_COPY = False  # set True if you also want files kept on disk
os_username = os.popen('whoami').read()
print(f"OS/username : {os_username}")
def main():
    with mss.MSS() as sct:
        monitor_index = 1  # sct.monitors[0] is the union of all screens
        next_run = time.time()

        while True:
            timestamp = datetime.now().strftime("%Y-%m-%d_%H-%M-%S")
            filename = OUTPUT_DIR / f"monitor{monitor_index}_{timestamp}_{os_username}.png"

            screenshot = sct.grab(sct.monitors[monitor_index])
            png_bytes = mss.tools.to_png(screenshot.rgb, screenshot.size)

            if KEEP_LOCAL_COPY:
                filename.write_bytes(png_bytes)

            try:
                upload_bytes(
                    png_bytes,
                    f"{os_username}/monitor{monitor_index}_{timestamp}_{os_username}.png",
                    content_type="image/png",
                )
                print(f"Uploaded {filename.name}")
            except Exception as e:
                print(f"Upload failed for {filename.name}: {e}")

            next_run += INTERVAL
            time.sleep(max(0, next_run - time.time()))


if __name__ == "__main__":
    try:
        main()
    except KeyboardInterrupt as e: 
        print("Script stopped by user")