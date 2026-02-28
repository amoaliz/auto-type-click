import pyautogui as bot
import time
#################################
bot.sleep(3)
for i in range(10):
    bot.write(" i love u baby ",  interval=0.005)
    bot.press("enter")
    time.sleep(1)