from selenium import webdriver
from selenium.webdriver.chrome.options import Options
from selenium.webdriver.common.by import By
from selenium.webdriver.common.keys import Keys
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from bs4 import BeautifulSoup
import pandas as pd
import time

BATTERY_KEYWORDS = ["battery", "lithium", "ev", "solar", "cell", "energy storage"]

def get_driver():
    options = Options()
    options.add_argument("--headless")
    options.add_argument("--disable-gpu")
    options.add_argument("--window-size=1920,1080")
    return webdriver.Chrome(options=options)

def clean_html_text(raw_html):
    return BeautifulSoup(raw_html, "html.parser").get_text().strip()

def scrape_bhel_tenders():
    url = "https://www.bhel.com/tenders"
    driver = get_driver()
    driver.get(url)
    time.sleep(4)

    tenders = []
    wait = WebDriverWait(driver, 10)
    page_counter = 0
    max_pages = 5  # Limit to first 5 pages

    while page_counter < max_pages:
        # Wait for rows to load
        try:
            wait.until(EC.presence_of_all_elements_located((By.CSS_SELECTOR, "tr.table.table-bordered.table-responsive.table-hovered")))
        except:
            print("⚠️ Timeout waiting for table.")
            break

        rows = driver.find_elements(By.CSS_SELECTOR, "tr.table.table-bordered.table-responsive.table-hovered")

        for row in rows:
            try:
                tds = row.find_elements(By.TAG_NAME, "td")
                if len(tds) < 4:
                    continue

                first_cell_html = tds[0].get_attribute("innerHTML")

                tender_no = ""
                if "Tender NIT Number" in first_cell_html:
                    tender_no = first_cell_html.split("Tender NIT Number :")[1].split("<br>")[0].strip()
                    tender_no = clean_html_text(tender_no)

                title = ""
                link = ""
                if "Tender Description" in first_cell_html and "<a" in first_cell_html:
                    part = first_cell_html.split('Tender Description :')[1]
                    link = part.split('href="')[1].split('"')[0]
                    title = clean_html_text(part.split("</a>")[0])

                notif_date = ""
                if "Date of Notification" in first_cell_html:
                    soup = BeautifulSoup(first_cell_html, "html.parser")
                    try:
                        notif_span = soup.find("span", id=True)
                        notif_date = notif_span.get_text(strip=True)
                    except:
                        notif_date = ""

                unit = tds[1].text.strip()
                open_date = tds[2].text.strip()
                close_date = tds[3].text.strip()

                if not any(kw in title.lower() for kw in BATTERY_KEYWORDS):
                    continue

                tenders.append({
                    "tender_no": tender_no,
                    "title": title,
                    "link": link,
                    "publish_date": notif_date,
                    "open_date": open_date,
                    "close_date": close_date,
                    "unit": unit,
                    "source": "BHEL",
                    "status": "New"
                })

            except Exception as e:
                print("⚠️ Row parsing error:", e)
                continue

        page_counter += 1  # Increment after successful page
        print(f"✅ Scraped page {page_counter}")

        # Click "Next" if available
        try:
            next_btn = driver.find_element(By.CSS_SELECTOR, "li.pager__item.pager__item--next")
            if 'pager__item--disabled' in next_btn.get_attribute("class"):
                break  # No more pages
            else:
                next_btn.click()
                time.sleep(3)
        except Exception:
            break  # No next button found

    driver.quit()
    return pd.DataFrame(tenders)
