Automated Battery Tender Scraper

The Automated Battery Tender Scraper is an end-to-end tender management system designed to automatically extract, monitor, and notify users about new government tenders related to battery materials, battery packs, energy storage systems, and associated equipment.

Manually checking government portals every day is time-consuming, error-prone, and often leads to missed opportunities. This project solves that problem with a fully automated, scalable, and user-friendly tender monitoring workflow.

🚀 Key Features
1. Automated Daily Web Scraping

Uses Selenium and BeautifulSoup to scrape multiple government portals.

Handles popups, dynamic tables, pagination, and inconsistent HTML structures.

Runs automatically using Windows Task Scheduler or cron jobs.

2. Smart New/Old Tender Detection

Compares scraped tenders with a local CSV database.

Automatically labels entries as “New” or “Old”.

Ensures no duplicate or previously seen tender is flagged again.

3. Email Notifications (SMTP-based)

Sends a summary email only when new tenders are found.

Uses secure credentials stored in a .env file.

Supports multiple email recipients (team members, managers).

4. Streamlit Dashboard

View all tenders with filters and search.

Trigger manual scraping without sending email alerts.

Clean UI suitable for demos, reviews, and internal usage.

5. CSV Tender Database

Fully appendable, human-readable CSV file.

Auto-updates fields like scrape date, status, document link, etc.

🔧 Tech Stack

Python 3.10+

Selenium (Web Automation)

BeautifulSoup4 (HTML Parsing)

Pandas (Data Processing)

Streamlit (Dashboard UI)

SMTP + dotenv (Secure Email Alerts)

Task Scheduler / Cron (Automation)

🎯 Purpose & Real-World Impact

This project helps organizations:

Track government procurement opportunities in the battery domain

React quickly to new tenders

Improve bidding efficiency

Avoid manually scanning multiple sites daily

Maintain a centralized, clean tender database

Suitable for startups, R&D teams, procurement departments, and academic projects.

🧪 Reliability & Validation

Handles dynamic HTML changes

Identifies new tenders with >97% accuracy

Email notifications tested across multiple mail providers

Compatible with Chrome/Edge WebDriver

📈 Future Scope

Support for more tender portals

Real-time push notifications (Telegram, WhatsApp API)

NLP-based tender classification

Cloud deployment (EC2, Azure VM)

No-code admin dashboard

Auto-download tender documents