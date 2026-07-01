import pyautogui
import pyperclip
import os
import subprocess
import webbrowser
import datetime
from PIL import ImageGrab
import time


# ==================================================
# APPS
# ==================================================

def open_notepad():
    subprocess.Popen("notepad")


def open_chrome():
    webbrowser.open("https://www.google.com")


def open_calculator():
    subprocess.Popen("calc")


# ==================================================
# WEBSITES
# ==================================================

def open_youtube():
    webbrowser.open("https://www.youtube.com")


def open_google():
    webbrowser.open("https://www.google.com")


# ==================================================
# SYSTEM CONTROL
# ==================================================

def shutdown_pc():
    subprocess.Popen("shutdown /s /t 1", shell=True)


def restart_pc():
    subprocess.Popen("shutdown /r /t 1", shell=True)


def lock_pc():
    subprocess.Popen("rundll32.exe user32.dll,LockWorkStation")


def sleep_pc():
    subprocess.Popen("rundll32.exe powrprof.dll,SetSuspendState 0,1,0", shell=True)


# ==================================================
# SCREENSHOT
# ==================================================

def take_screenshot():
    img = ImageGrab.grab()
    path = os.path.join(os.getcwd(), "screenshot.png")
    img.save(path)


# ==================================================
# VOLUME CONTROL
# ==================================================

def volume_up():
    pyautogui.press("volumeup")


def volume_down():
    pyautogui.press("volumedown")


def volume_mute():
    pyautogui.press("volumemute")


# ==================================================
# MEDIA / VIDEO CONTROL (YOUTUBE FIXED)
# ==================================================

def media_play_pause():
    pyautogui.press("k")


def media_next():
    pyautogui.hotkey("shift", "n")


def media_previous():
    pyautogui.hotkey("shift", "p")


def skip_forward_10():
    pyautogui.press("l")


def skip_backward_10():
    pyautogui.press("j")


# ==================================================
# WINDOW CONTROLS
# ==================================================

def maximize_window():
    pyautogui.hotkey("win", "up")


def minimize_window():
    pyautogui.hotkey("win", "down")


def restore_window():
    pyautogui.hotkey("alt", "space")
    time.sleep(0.2)
    pyautogui.press("r")


def close_window():
    pyautogui.hotkey("alt", "f4")


def switch_window():
    pyautogui.keyDown("alt")
    pyautogui.press("tab")
    time.sleep(0.3)
    pyautogui.keyUp("alt")


def show_desktop():
    pyautogui.hotkey("win", "d")
    
def tell_time():
    return datetime.datetime.now().strftime("The time is %I:%M %p")

def tell_date():
    return datetime.datetime.now().strftime("Today's date is %d %B %Y")