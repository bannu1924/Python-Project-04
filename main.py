import requests
from bs4 import BeautifulSoup
import json
import time

# Website URL
URL = "https://quotes.toscrape.com/"

# Store extracted quotes
quotes_data = []

# Request headers
headers = {
    "User-Agent": "Mozilla/5.0"
}


def scrape_quotes():
    page = 1

    while page <= 2:
        print(f"\nFetching page {page}...")

        try:
            response = requests.get(
                URL + f"page/{page}/",
                headers=headers,
                timeout=10
            )

            response.raise_for_status()

            soup = BeautifulSoup(response.text, "html.parser")

            quotes = soup.select(".quote")

            if not quotes:
                print("No quotes found.")
                break

            for quote in quotes:
                text = quote.select_one(".text")
                author = quote.select_one(".author")
                tags = quote.select(".tag")

                if text and author:
                    quotes_data.append({
                        "quote": text.get_text(strip=True),
                        "author": author.get_text(strip=True),
                        "tags": [
                            tag.get_text(strip=True)
                            for tag in tags
                        ]
                    })

            page += 1
            time.sleep(2)

        except requests.exceptions.RequestException as error:
            print("Website request failed:", error)
            break

    # Save data into JSON
    with open("quotes.json", "w", encoding="utf-8") as file:
        json.dump(
            quotes_data,
            file,
            indent=4,
            ensure_ascii=False
        )

    print("\nScraping completed!")
    print("Total quotes collected:", len(quotes_data))
    print("Data saved in quotes.json")


if __name__ == "__main__":
    scrape_quotes()