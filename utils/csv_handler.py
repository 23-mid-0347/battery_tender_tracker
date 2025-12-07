import pandas as pd
import os

CSV_PATH = "data/tenders.csv"

def load_existing_tenders():
    if os.path.exists(CSV_PATH):
        return pd.read_csv(CSV_PATH)
    return pd.DataFrame()

def save_new_tenders(scraped_df):
    if scraped_df.empty:
        print("✅ No new tenders found.")
        return

    os.makedirs(os.path.dirname(CSV_PATH), exist_ok=True)

    scraped_df["tender_no"] = scraped_df["tender_no"].astype(str)
    scraped_df["title"] = scraped_df["title"].astype(str)

    existing_df = load_existing_tenders()

    if not existing_df.empty:
        existing_df["tender_no"] = existing_df["tender_no"].astype(str)
        existing_df["title"] = existing_df["title"].astype(str)

        # Mark all existing tenders as "Old"
        existing_df["status"] = "Old"

        # Identify new tenders (not in existing)
        merged = pd.merge(
            scraped_df,
            existing_df[["tender_no", "title"]],
            on=["tender_no", "title"],
            how="left",
            indicator=True
        )
        new_tenders = scraped_df[merged["_merge"] == "left_only"].copy()
        new_tenders["status"] = "New"

        # Keep old tenders + add new ones
        final_df = pd.concat([existing_df, new_tenders], ignore_index=True)
        final_df.drop_duplicates(subset=["tender_no", "title"], keep="last", inplace=True)

    else:
        # First run
        scraped_df["status"] = "New"
        final_df = scraped_df

    final_df.to_csv(CSV_PATH, index=False)
    print(f"✅ {len(scraped_df[scraped_df['status'] == 'New'])} new tender(s) saved. Total tenders: {len(final_df)}")
