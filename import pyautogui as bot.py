import pyautogui as bot
import time
import pyperclip

bot.sleep(3)

text = "نترس دارم ربات تست میکنم  "

for i in range(50):
    pyperclip.copy(text)
    bot.hotkey('ctrl', 'v')
    bot.press('enter')
    time.sleep(1)
    
    if i % 2 == 0:
        bot.write("-----------")
        bot.press('enter')
