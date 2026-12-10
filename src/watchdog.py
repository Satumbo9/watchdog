import mss 
import datetime 

date_format = datetime.datetime.now()

# Code Boilerplate 


with mss.MSS() as sct: 
    # Capture the entire screen 
    screenshot = sct.grab(sct.monitors[0])


#Save to file 
mss.tools.to_png(screenshot.rgb, screenshot.size, output=f'screen_test_{date_format}.png')


