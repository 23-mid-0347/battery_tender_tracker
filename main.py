# main.py

from scraper.scrape_gem import scrape_gem_battery_tenders

print("Scraping Gem Portal:")
df = scrape_gem_battery_tenders()


#from scraper.scrape_ntpc import scrape_ntpc_official

#print("Scraping NTPC portal:")
#df = scrape_ntpc_official()


# main.py
from scraper.scrape_bhel import scrape_bhel_tenders
from utils.csv_handler import save_new_tenders, load_existing_tenders
from notifier.emailer import send_email  # 🔽 NEW LINE

import os

# Ensure data/ folder exists
os.makedirs("data", exist_ok=True)

print("Scraping BHEL Tenders...")
scraped_df = scrape_bhel_tenders()
print(scraped_df)

# ✅ Just save directly, let the function handle status logic
save_new_tenders(scraped_df)

# ✅ Reload updated CSV to verify status update worked
final_df = load_existing_tenders()
print(final_df)

# 🔽 Get only new tenders (status == "New" AND just scraped)
new_only = final_df[final_df["status"] == "New"]

# 🔽 Send email only if new tenders found
send_email(new_only, recipient_emails=["skullexxrr@gmail.com,poojasuresh1905@gmail.com"])  # change to your email
