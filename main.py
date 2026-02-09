from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.common.keys import Keys
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
import time
import pandas as pd
from selenium.webdriver.chrome.options import Options

options = Options()
options.add_argument("--disable-background-networking")
options.add_argument("--disable-sync")
options.add_argument("--disable-extensions")
options.add_argument("--disable-default-apps")
options.add_argument("--disable-component-update")
options.add_argument("--no-first-run")
options.add_argument("--no-service-autorun")
options.add_argument("--disable-features=OptimizationHints")

driver = webdriver.Chrome(options=options)

search_query = "jajanan dekat malioboro"

driver.get(f"https://www.google.com/maps/search/{search_query}/")

time.sleep(5)
data = []

while True:
  jajanan = driver.find_elements(By.CSS_SELECTOR, ".hfpxzc")

  if len(jajanan) >= 20:
    break

  driver.find_element(By.TAG_NAME, "body").send_keys(Keys.END)

  time.sleep(3)

jajanan = driver.find_elements(By.CSS_SELECTOR, ".hfpxzc")

data = []

for i in range(20):
    try:
        # ambil ulang list setiap loop
        jajanan = WebDriverWait(driver, 10).until(
            EC.presence_of_all_elements_located((By.CSS_SELECTOR, ".hfpxzc"))
        )

        driver.execute_script("arguments[0].scrollIntoView();", jajanan[i])
        time.sleep(1)

        driver.execute_script("arguments[0].click();", jajanan[i])
        time.sleep(3)

        # ambil nama
        name = WebDriverWait(driver, 10).until(
            EC.presence_of_element_located((By.CSS_SELECTOR, "h1.DUwDvf"))
        ).text

        print(f"{i+1}. {name}")
        data.append({"Name": name})

    except Exception as e:
        print(f"Skip {i+1}: {e}")
    
df = pd.DataFrame(data)
df.to_csv("jajanan.csv", index=False)

print("Data is saved to jajanan.csv")
driver.quit()
