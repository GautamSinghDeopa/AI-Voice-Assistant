"""
apps.py

Launch desktop applications and websites.
"""

import os
import subprocess
import webbrowser


# ----------------------------------------
# Helper Function
# ----------------------------------------

def launch_application(paths):
    """
    Try to launch an application from a list of possible paths.

    Returns:
        True if launched successfully, otherwise False.
    """

    for path in paths:
        if os.path.exists(path):
            try:
                subprocess.Popen(path)
                return True
            except Exception as e:
                print(f"Error launching {path}: {e}")

    return False


# ----------------------------------------
# Chrome
# ----------------------------------------

def open_chrome():

    chrome_paths = [
        r"C:\Program Files\Google\Chrome\Application\chrome.exe",
        r"C:\Program Files (x86)\Google\Chrome\Application\chrome.exe",
    ]

    if not launch_application(chrome_paths):
        webbrowser.open("https://www.google.com")


# ----------------------------------------
# Microsoft Edge
# ----------------------------------------

def open_edge():

    edge_paths = [
        r"C:\Program Files (x86)\Microsoft\Edge\Application\msedge.exe",
        r"C:\Program Files\Microsoft\Edge\Application\msedge.exe",
    ]

    if not launch_application(edge_paths):
        webbrowser.open("https://www.microsoft.com/edge")


# ----------------------------------------
# Firefox
# ----------------------------------------

def open_firefox():

    firefox_paths = [
        r"C:\Program Files\Mozilla Firefox\firefox.exe",
        r"C:\Program Files (x86)\Mozilla Firefox\firefox.exe",
    ]

    if not launch_application(firefox_paths):
        webbrowser.open("https://www.mozilla.org/firefox")


# ----------------------------------------
# VS Code
# ----------------------------------------

def open_vscode():

    vscode_paths = [
        os.path.expandvars(
            r"%LocalAppData%\Programs\Microsoft VS Code\Code.exe"
        ),
        r"C:\Program Files\Microsoft VS Code\Code.exe",
    ]

    launch_application(vscode_paths)


# ----------------------------------------
# Notepad
# ----------------------------------------

def open_notepad():
    subprocess.Popen("notepad.exe")


# ----------------------------------------
# Calculator
# ----------------------------------------

def open_calculator():
    subprocess.Popen("calc.exe")


# ----------------------------------------
# Paint
# ----------------------------------------

def open_paint():
    subprocess.Popen("mspaint.exe")


# ----------------------------------------
# Command Prompt
# ----------------------------------------

def open_cmd():
    subprocess.Popen("cmd.exe")


# ----------------------------------------
# PowerShell
# ----------------------------------------

def open_powershell():
    subprocess.Popen("powershell.exe")


# ----------------------------------------
# Websites
# ----------------------------------------

def open_youtube():
    webbrowser.open("https://www.youtube.com")


def open_google():
    webbrowser.open("https://www.google.com")


def open_github():
    webbrowser.open("https://github.com")


def open_chatgpt():
    webbrowser.open("https://chat.openai.com")


# ----------------------------------------
# Testing
# ----------------------------------------

if __name__ == "__main__":

    print("Testing applications...")

    open_notepad()