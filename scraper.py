import undetected_chromedriver as uc
from selenium.webdriver.common.by import By
import time
import sys

# Get form values from command-line args
case_type = sys.argv[1]
case_number = sys.argv[2]
filing_year = sys.argv[3]

driver = uc.Chrome()
driver.get("https://delhihighcourt.nic.in/")
time.sleep(8)

driver.find_element(By.NAME, "ctype").send_keys(case_type)
driver.find_element(By.NAME, "cnumber").send_keys(case_number)
driver.find_element(By.NAME, "cyear").send_keys(filing_year)

driver.find_element(By.NAME, "B1").click()
time.sleep(5)

driver.save_screenshot("court_result.png")
driver.quit()
