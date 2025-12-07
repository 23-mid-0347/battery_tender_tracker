# scraper/scrape_gem.py

from selenium import webdriver
from selenium.webdriver.chrome.options import Options
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
import pandas as pd
import time

BATTERY_KEYWORDS = ["battery", "lithium", "ev", "solar", "energy storage"]

def get_driver():
    options = Options()
    options.add_argument("--headless")
    options.add_argument("--disable-gpu")
    options.add_argument("--window-size=1920,1080")
    driver = webdriver.Chrome(options=options)
    return driver

def scrape_gem_battery_tenders():
    driver = get_driver()
    url = "https://mkp.gem.gov.in/tenders"
    driver.get(url)

    wait = WebDriverWait(driver, 10)
    try:
        wait.until(EC.presence_of_all_elements_located((By.CSS_SELECTOR, ".tender-card-title")))
    except:
        print("Timeout: No tender cards loaded.")
        driver.quit()
        return pd.DataFrame()

    # Scroll to bottom to load more tenders if needed (simulate infinite scroll)
    for _ in range(3):
        driver.execute_script("window.scrollTo(0, document.body.scrollHeight);")
        time.sleep(2)

    tenders = []
    cards = driver.find_elements(By.CSS_SELECTOR, ".tender-card-title")

    for card in cards:
        try:
            title = card.text.strip()
            if any(keyword in title.lower() for keyword in BATTERY_KEYWORDS):
                parent = card.find_element(By.XPATH, "./ancestor::div[contains(@class,'card')]")
                link = card.get_attribute("href")
                date_element = parent.find_element(By.CSS_SELECTOR, ".tender-card-date span")
                publish_date = date_element.text.strip() if date_element else "N/A"

                tenders.append({
                    "title": title,
                    "link": link,
                    "publish_date": publish_date,
                    "source": "GEM",
                    "status": "New"
                })
        except Exception as e:
            print("Error parsing card:", e)
            continue

    driver.quit()
    return pd.DataFrame(tenders)
