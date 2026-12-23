import pyautogui  # type: ignore[reportMissingModuleSource]
import requests
from bs4 import BeautifulSoup
from openpyxl import Workbook, load_workbook
import time 
from datetime import datetime
import os

pyautogui.FAILSAFE = True
pyautogui.PAUSE = .5

print("Starting the daily report automation script...")

print("Step 1: Minimize all windows to access the desktop.")
pyautogui.hotkey("win", "d")  # Minimize all windows
time.sleep(2)  # Wait for the desktop to be visible

print("Step 2: Open the Run dialog.")

pyautogui.hotkey("win", "r")  # Open the Run dialog
time.sleep(1)  # Wait for the Run dialog to open

print("Step 3: Type 'chrome' to open Google Chrome.")

pyautogui.write("chrome", interval=0.1)  # Type 'chrome' to open Google Chrome
pyautogui.press("enter")  # Press Enter to launch Chrome
time.sleep(2)  # Wait for Chrome to open

print("Step 4: Navigate to the daily report webpage.")
url = "https://www.theweathernetwork.com/en/city/in/tamil-nadu/navalur/current"

pyautogui.write(url, interval=0.05)
pyautogui.press('enter')
time.sleep(8)

# Step 3: Read the website

headers = {
    "User-Agent": "Mozilla/5.0"
}

try:
    response = requests.get(
        url,
        headers=headers,
        timeout=20
    )

    print("Status Code:", response.status_code)
    print("Response Type:", type(response))
    print("Response Text:", response.text[:500])

except requests.exceptions.RequestException as e:
    print("Request Error:", e)

if response.status_code == 200:
    soup = BeautifulSoup(response.content, "html.parser")

    # Extract location
    location_element = soup.select_one(".gpRhGh")
    location = location_element.get_text(strip=True) if location_element else "N/A"

    # Step 4: Prepare Excel file
    excel_file = f"{datetime.now().strftime('%Y-%m-%d')}_daily_report.xlsx"

    if os.path.exists(excel_file):
        workbook = load_workbook(excel_file)
        sheet = workbook.active
    else:
        workbook = Workbook()
        sheet = workbook.active
        sheet.title = "Weather Report"
        sheet.append([f"{location} - Weather Report"])    

        elements = soup.find_all(class_="sc-iaJaUu")
        # Step 5: Add data to a new row
        for element in elements:
           sheet.append([
               element.find(class_="eloBeW").get_text(strip=True),
               element.find(class_="flex-col").find(class_="text-2xl").get_text(strip=True),
           ]) 

        # Step 6: Save Excel
        workbook.save(excel_file)
        
        print("Weather information saved successfully!")

        os.startfile(excel_file)
        time.sleep(5)

        pyautogui.hotkey("win", "up")
        time.sleep(2)

        pyautogui.screenshot().save(
            f"{datetime.now().strftime('%Y-%m-%d')}_report_screenshot.png"
        )
        
else:
    print("Website access failed:", response.status_code)