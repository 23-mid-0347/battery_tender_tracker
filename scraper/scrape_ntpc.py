from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.chrome.options import Options
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
import time

def scrape_ntpc_official():
    print("Scraping NTPC portal:")
    chrome_options = Options()
    chrome_options.add_argument("--disable-gpu")
    chrome_options.add_argument("--window-size=1920,1080")
    chrome_options.add_argument("--start-maximized")
    chrome_options.add_argument("--disable-blink-features=AutomationControlled")
    
    # Use headless only if needed
    # chrome_options.add_argument("--headless=new")

    driver = webdriver.Chrome(options=chrome_options)
    driver.get("https://ntpctender.ntpc.co.in/")

    try:
        wait = WebDriverWait(driver, 15)

        # ✅ 1. Wait for the popup to appear and close it
        try:
            popup_button = wait.until(EC.element_to_be_clickable((By.CLASS_NAME, "close")))  # Update selector if needed
            popup_button.click()
            time.sleep(1)
        except:
            print("⚠️ No popup found or already closed.")

        # ✅ 2. Scroll down to where the tender table is
        driver.execute_script("window.scrollTo(0, document.body.scrollHeight);")
        time.sleep(2)

        # ✅ 3. Wait for table to load
        table = wait.until(EC.presence_of_element_located((By.TAG_NAME, "table")))

        # ✅ 4. Extract tender data
        rows = table.find_elements(By.TAG_NAME, "tr")
        tenders = []

        for row in rows[1:]:  # skip header
            cells = row.find_elements(By.TAG_NAME, "td")
            if len(cells) < 6:
                continue

            tenders.append({
                "tender_ref": cells[1].text.strip(),
                "title": cells[2].text.strip(),
                "applicable_for": cells[3].text.strip(),
                "source": cells[4].text.strip(),
                "last_date": cells[5].text.strip(),
                "details_link": cells[6].find_element(By.TAG_NAME, "a").get_attribute("href")
            })

        driver.quit()
        return tenders

    except Exception as e:
        driver.quit()
        print("⚠️ Error scraping NTPC:", e)
        return []
 