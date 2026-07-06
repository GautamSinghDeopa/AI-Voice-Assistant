"""
system.py

Windows system automation for Jarvis.
"""

import os
import ctypes
import pyautogui


# ----------------------------------------
# Power Controls
# ----------------------------------------

def shutdown_pc():
    """Shutdown Windows after 5 seconds."""
    try:
        os.system("shutdown /s /t 5")
    except Exception as e:
        print(f"Shutdown Error: {e}")


def restart_pc():
    """Restart Windows after 5 seconds."""
    try:
        os.system("shutdown /r /t 5")
    except Exception as e:
        print(f"Restart Error: {e}")


def cancel_shutdown():
    """Cancel a pending shutdown/restart."""
    try:
        os.system("shutdown /a")
    except Exception as e:
        print(f"Cancel Shutdown Error: {e}")


def lock_pc():
    """Lock the current Windows session."""
    try:
        ctypes.windll.user32.LockWorkStation()
    except Exception as e:
        print(f"Lock Error: {e}")


def sleep_pc():
    """Put Windows into sleep mode."""
    try:
        os.system("rundll32.exe powrprof.dll,SetSuspendState Sleep")
    except Exception as e:
        print(f"Sleep Error: {e}")


# ----------------------------------------
# Volume Controls
# ----------------------------------------

def volume_up():
    try:
        pyautogui.press("volumeup")
    except Exception as e:
        print(f"Volume Up Error: {e}")


def volume_down():
    try:
        pyautogui.press("volumedown")
    except Exception as e:
        print(f"Volume Down Error: {e}")


def volume_mute():
    try:
        pyautogui.press("volumemute")
    except Exception as e:
        print(f"Mute Error: {e}")


# ----------------------------------------
# Window Controls
# ----------------------------------------

def show_desktop():
    try:
        pyautogui.hotkey("win", "d")
    except Exception as e:
        print(f"Desktop Error: {e}")


def minimize_window():
    try:
        pyautogui.hotkey("win", "down")
    except Exception as e:
        print(f"Minimize Error: {e}")


def maximize_window():
    try:
        pyautogui.hotkey("win", "up")
    except Exception as e:
        print(f"Maximize Error: {e}")


def switch_window():
    try:
        pyautogui.hotkey("alt", "tab")
    except Exception as e:
        print(f"Switch Window Error: {e}")


# ----------------------------------------
# Testing
# ----------------------------------------

if __name__ == "__main__":

    print("Testing system module...")

    # Uncomment one command at a time.

    # volume_up()
    # volume_down()
    # volume_mute()

    # show_desktop()
    # minimize_window()
    # maximize_window()
    # switch_window()

    print("Done.")