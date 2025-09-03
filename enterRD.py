import pyautogui
import pygetwindow as gw
from pynput.keyboard import Controller
import time
 
def doubleClick(): 
    pyautogui.click()
    pyautogui.click()
 
app_name = '(remote desktop app)'
keyboard = Controller()
 
optionHeight = 40
heightLarge = 300
 
x = 0
y = 0
 
mode = input(" 1 - Section1 | 2 - Section2  | 3 - Section3 ")
filiali = input("Search: ")
salaro = 1
 
if mode == "3":
    salaro = input("Counter: ")
 
    # Get the list of windows with the specified title
windows = gw.getWindowsWithTitle(app_name)
 
if windows:
    window = windows[0]
 
    # Check if the window is minimized
    if window.isMinimized:
        window.restore()  # Restore the window if it is minimized
 
    window.activate()  # Activate the window
 
time.sleep(1)
 
x = x + optionHeight + heightLarge
y = y + 575 + int(mode) * optionHeight
pyautogui.moveTo(x, y)
pyautogui.click()
 
y = y - heightLarge - int(mode) * optionHeight
x = x + optionHeight * 10
 
pyautogui.moveTo(x, y)
doubleClick()
 
x = x + optionHeight * 3
y = y + heightLarge
 
pyautogui.moveTo(x, y)
pyautogui.click()
 
x = x - optionHeight - int(mode) * optionHeight - 20
y = y - heightLarge - optionHeight + 5
 
pyautogui.moveTo(x, y)
doubleClick()
keyboard.type(filiali)
 
y = y + optionHeight * 0.5  + int(salaro) * optionHeight
 
pyautogui.moveTo(x, y)
doubleClick()
 
x = x + 6 * optionHeight
y = -y
 
pyautogui.move(x, y)
doubleClick()
 
 
