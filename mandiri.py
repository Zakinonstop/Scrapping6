from selenium import webdriver
from selenium.webdriver.common.by import By 
from selenium.webdriver.common.keys import Keys
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
import time

driver = webdriver.Chrome()
wait = WebDriverWait(driver, 10)

driver.get("https://www.google.com/maps")

search_box = wait.until(
  EC.presence_of_element_located((By.CLASS_NAME, "UGojuc"))
)

search_box.send_keys("warung dekat malioboro")
search_box.send_keys(Keys.ENTER)

time.sleep(2)

# feed = wait.until(
#   EC.presence_of_element_located((By.CLASS_NAME, "hfpxzc"))
# )

feed = wait.until(
  EC.presence_of_element_located((By.XPATH, "//div[@role='feed']"))
)

try:
  feed = driver.find_element(By.XPATH, "//div[@role='feed']")
  print("Feed ada")
except:
  print("Feed tidak ada")

for _ in range(5):
  driver.execute_script(
    'arguments[0].scrollTop = arguments[0].scrollHeight', feed
  )
  time.sleep(2)

places = driver.find_elements(By.CLASS_NAME, "hfpxzc")

print("Total Place", len(places))

driver.quit()