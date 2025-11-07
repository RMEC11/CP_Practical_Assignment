import time
from selenium import webdriver
from selenium.webdriver.common.by import By
from openpyxl import load_workbook

file_path = "./products.xlsx"
workbook = load_workbook(file_path)
sheet = workbook.active

for row in range(2, sheet.max_row + 1):
    url = sheet.cell(row=row, column=1).value
    if not url:
        continue

    driver = webdriver.Chrome()
    driver.get(url)
    driver.maximize_window()
    time.sleep(3)

    try:
        price_element = driver.find_element(By.XPATH, "//div[contains(@class,'NewPriceBox')]")
        price = price_element.text.strip()
    except Exception as e:
        price = "Not Found"
        print(f"Price not found for {url}: {e}")
    driver.quit()

    sheet.cell(row=row, column=2).value = price
    print(f"{url} → {price}")

workbook.save(file_path)
print("Prices updated successfully in Excel!")
