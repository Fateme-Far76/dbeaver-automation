
from pywinauto import Application
import pyautogui
import time
import pyperclip

# --- Configuration ---
DB_DETAILS = {
    "host": "af-agent-rafa-dev.che40quo8pfl.us-east-1.rds.amazonaws.com",
    "database": "agent_rafa_db",
    "password": "bnv897&*nb0paE4&%"
}

# --- Step 1: Launch DBeaver ---
app = Application(backend="uia").start(r"C:\Users\mh_ho\AppData\Local\DBeaver\dbeaver.exe")  # Adjust path if needed
time.sleep(10)

# --- Step 2: Open new connection ---
pyautogui.hotkey("ctrl", "shift", "n")
time.sleep(2)

# --- Step 3: Select PostgreSQL ---
pyautogui.write("PostgreSQL", interval=0.1)
time.sleep(2)
pyautogui.press("enter")    
pyautogui.press("enter")    
time.sleep(2)

# --- Step 4: Fill in connection details ---
pyautogui.press("tab")
pyautogui.hotkey('ctrl','a')
time.sleep(1)
pyautogui.press('backspace')
time.sleep(1)
pyautogui.write(DB_DETAILS["host"])
time.sleep(2)
pyautogui.press("tab")
time.sleep(1)
pyautogui.press("tab")
time.sleep(1)
pyautogui.hotkey('ctrl','a')
time.sleep(1)
pyautogui.press('backspace')
time.sleep(1)
pyautogui.write(DB_DETAILS["database"])
time.sleep(2)
pyautogui.press("tab")
time.sleep(1)
pyautogui.press("space")
time.sleep(1)
pyautogui.press("tab")
time.sleep(1)
pyautogui.press("tab")
time.sleep(1)
pyautogui.press("tab")
time.sleep(1)
pyautogui.write(DB_DETAILS["password"])
time.sleep(2)
pyautogui.press("enter")
time.sleep(2)

# --- Step 5: Execute the query ---
pyautogui.press('f3')
time.sleep(2)
pyautogui.write('select count(*) from event_logs')
time.sleep(10)
pyautogui.hotkey('ctrl','enter')
time.sleep(5)
pyautogui.hotkey('ctrl','shift','t')
time.sleep(3)
pyautogui.hotkey('ctrl','c')
result = pyperclip.paste()
print(result)
pyautogui.hotkey('alt','f4')