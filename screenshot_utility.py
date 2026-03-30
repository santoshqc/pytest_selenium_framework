import os
from datetime import datetime

def take_screenshot(driver,name="screenshot"):
    folder= "screenshot"
    if not os.path.exists(folder):
        os.mkdir(folder)

        timestamp = datetime.now().strftime("%Y%m%d-%H%M%S")
        filepath= folder+"/"+name+"_"+timestamp+".png"

        driver.save_screenshot(filepath)
        print(f"Screenshot saved to {filepath}")
