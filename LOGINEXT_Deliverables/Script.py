import time
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.common.keys import Keys
import openpyxl

driver = webdriver.Chrome()
driver.maximize_window()
driver.get("https://maps.google.com")
time.sleep(5)

try:
    directions_button = WebDriverWait(driver, 20).until(
        EC.element_to_be_clickable((By.XPATH, "//button[@data-value='Directions' or contains(@aria-label,'Directions')]"))
    )
    directions_button.click()
except:
    driver.get("https://www.google.com/maps/dir/")
time.sleep(3)

inputs = WebDriverWait(driver, 15).until(
    EC.presence_of_all_elements_located((By.CLASS_NAME, "tactile-searchbox-input"))
)
inputs[0].send_keys("Bhandup West, Mumbai")
inputs[1].send_keys("91 Springboard, Vikhroli" + Keys.ENTER)
time.sleep(3)

panel = WebDriverWait(driver, 15).until(
    EC.presence_of_element_located((By.XPATH, "//div[contains(@aria-label,'Directions from') or @role='region']"))
)
for _ in range(5):
    driver.execute_script("arguments[0].scrollBy(0, 300);", panel)
    time.sleep(0.5)

steps = driver.find_elements(By.XPATH, "//div[@role='listitem']//div[contains(@aria-label,'Step') or contains(@class,'step')]//span")
instructions = [step.text for step in steps if step.text.strip()]

workbook = openpyxl.Workbook()
sheet = workbook.active
sheet.title = "Driving Instructions"
sheet.append(["Step", "Instruction"])
for idx, instr in enumerate(instructions, start=1):
    sheet.append([idx, instr])
workbook.save("driving_instructions.xlsx")

driver.save_screenshot("google_maps_screenshot.png")
driver.quit()