from bs4 import BeautifulSoup
import requests
import pandas as pd
from sqlalchemy import create_engine


# ==============================
# SCRAPER CLASS
# ==============================

class BsScraper:
    def __init__(self):
        self.target_url = "https://www.sidhakura.com/policy?page="
        self.news_list = []

    def scrape_page(self, page=1):
        headers = {
            "User-Agent": "Mozilla/5.0"
        }

        response = requests.get(
            f"{self.target_url}{page}",
            headers=headers
        )

        if response.status_code != 200:
            print(f"Failed to fetch page {page}")
            return

        soup = BeautifulSoup(response.text, "html.parser")

        full_news_div = soup.find("div", {"class": "full-samachar-list"})

        if not full_news_div:
            return

        for item in full_news_div.find_all("div"):

            title_tag = item.find("h2")
            image_tag = item.find("img")
            date_tag = item.find("span")

            if title_tag and image_tag and date_tag:

                a_tag = title_tag.find("a")
                if not a_tag:
                    continue

                title = a_tag.text.strip()
                image = image_tag.get("data-src") or image_tag.get("src")
                publish_date = date_tag.text.strip()

                self.news_list.append({
                    "title": title,
                    "image": image,
                    "publish_date": publish_date
                })

    def scrape_all(self, start=1, end=5):
        for page in range(start, end + 1):
            print(f"Scraping Page {page}...")
            self.scrape_page(page)


# ==============================
# DATABASE CLASS
# ==============================

class SQLUtils:
    DB_NAME = "ok_test3"
    DB_USER = "postgres"
    DB_PASS = "12345@"
    DB_HOST = "localhost"
    DB_PORT = "5433"

    def __init__(self):
        self.url = (
            f"postgresql://{self.DB_USER}:{self.DB_PASS}"
            f"@{self.DB_HOST}:{self.DB_PORT}/{self.DB_NAME}"
        )
        self.engine = create_engine(self.url)

    def insert_dataframe(self, df, table_name="news_table"):
        try:
            df.to_sql(
                name=table_name,
                con=self.engine,
                if_exists="append",
                index=False
            )
            print("✅ Data Inserted Successfully!")
        except Exception as e:
            print(f"❌ Error inserting data: {e}")


# ==============================
# MAIN PIPELINE
# ==============================

if __name__ == "__main__":

    # 1️⃣ SCRAPE DATA
    scraper = BsScraper()
    scraper.scrape_all(1, 4)

    print(f"Total Scraped: {len(scraper.news_list)}")

    # 2️⃣ CONVERT TO DATAFRAME
    df = pd.DataFrame(scraper.news_list)

    # 3️⃣ INSERT INTO DATABASE
    if not df.empty:
        db = SQLUtils()
        db.insert_dataframe(df)
    else:
        print("No data to insert.")