# dashboard/app.py

import streamlit as st
import pandas as pd
import os
import sys
import time
from datetime import datetime
import plotly.express as px

# Enable cross-folder imports
sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), "..")))

from scraper.scrape_gem import scrape_gem_battery_tenders
from scraper.scrape_bhel import scrape_bhel_tenders
from scraper.scrape_ntpc import scrape_ntpc_official
from utils.csv_handler import save_new_tenders, load_existing_tenders
from notifier.emailer import send_email  # Add this line

st.set_page_config(page_title="Battery Tender Tracker", layout="wide")

# ──────────────────────────────
# SIDEBAR — Manual Scraping
# ──────────────────────────────

st.sidebar.title("🔍 Manual Scraping")

with st.sidebar:
    st.markdown("---")
    scrape_option = st.radio("Choose scraping source:", ["None", "GEM", "BHEL", "NTPC", "Scrape All"])
    if st.button("🚀 Start Scraping"):
        with st.spinner("🔄 Scraping in progress... Please do not press any key or button."):
            time.sleep(1)

            if scrape_option == "GEM":
                df = scrape_gem_battery_tenders()
                save_new_tenders(df)
                st.success("✅ GEM tenders scraped.")

            elif scrape_option == "BHEL":
                df = scrape_bhel_tenders()
                save_new_tenders(df)
                st.success("✅ BHEL tenders scraped.")

            elif scrape_option == "NTPC":
                df = scrape_ntpc_official()
                save_new_tenders(df)
                st.success("✅ NTPC tenders scraped.")

            elif scrape_option == "Scrape All":
                for func, name in [
                    (scrape_gem_battery_tenders, "GEM"),
                    (scrape_bhel_tenders, "BHEL"),
                    (scrape_ntpc_official, "NTPC"),
                ]:
                    df = func()
                    save_new_tenders(df)
                    st.success(f"✅ {name} tenders scraped.")
            else:
                st.warning("⚠️ Please select a source to scrape.")

        # Save scrape time
        with open("data/last_scrape.txt", "w") as f:
            f.write(datetime.now().strftime("%Y-%m-%d %H:%M:%S"))

        st.sidebar.success("🎉 Scraping complete!")

    # Show last scrape timestamp
    if os.path.exists("data/last_scrape.txt"):
        with open("data/last_scrape.txt") as f:
            last_time = f.read().strip()
            st.markdown(f"🕒 **Last Scrape:** `{last_time}`")

# ──────────────────────────────
# MAIN AREA — Tender Viewer
# ──────────────────────────────

st.title("📊 Battery Tender Dashboard")

df_all = load_existing_tenders()

if df_all.empty:
    st.info("No tenders available.")
else:
    st.markdown("### 🔎 Filter Tenders")

    # Filters
    selected_sources = st.multiselect("Filter by Source:", options=sorted(df_all["source"].unique()), default=list(df_all["source"].unique()))
    selected_status = st.multiselect("Filter by Status:", options=["New", "Old"], default=["New"])
    keyword = st.text_input("Search by keyword in title:")

    filtered_df = df_all[
        (df_all["source"].isin(selected_sources)) &
        (df_all["status"].isin(selected_status)) &
        (df_all["title"].str.contains(keyword, case=False, na=False))
    ]

    st.markdown(f"### 📄 Showing {len(filtered_df)} tender(s)")

    # Color code: highlight new tenders
    def highlight_new(s):
        return ['background-color: #d4edda' if v == 'New' else '' for v in s]

    st.dataframe(
        filtered_df.style.apply(highlight_new, subset=['status']),
        use_container_width=True
    )

    # ──────────────────────────────
    # 📈 Analytics Section
    # ──────────────────────────────

    st.markdown("---")
    st.subheader("📊 Analytics")

    col1, col2 = st.columns(2)

    with col1:
        pie_fig = px.pie(df_all, names='source', title='Tenders by Source')
        st.plotly_chart(pie_fig, use_container_width=True)

    with col2:
        status_fig = px.pie(df_all, names='status', title='Tenders by Status')
        st.plotly_chart(status_fig, use_container_width=True)

    if "publish_date" in df_all.columns:
        df_all['publish_date'] = pd.to_datetime(df_all['publish_date'], format="%d/%m/%Y", errors='coerce')
        time_chart = df_all.groupby(df_all['publish_date'].dt.date).size().reset_index(name='count')
        line_fig = px.line(time_chart, x='publish_date', y='count', title='Tenders Over Time')
        st.plotly_chart(line_fig, use_container_width=True)

    # ──────────────────────────────
    # 📤 Manual Email Trigger
    # ──────────────────────────────

    st.markdown("---")
    if st.button("📧 Send Email for These Tenders"):
        if filtered_df.empty:
            st.warning("No tenders to email.")
        else:
            send_email(filtered_df, ["skullexxrr@gmail.com, poojasuresh1905@gmail.com"])  # Change email as needed and also add multiple email using " , " 
