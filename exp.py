
import requests
from bs4 import BeautifulSoup
import json
import time

# Website URL
BASE_URL = "https://quotes.toscrape.com/"

# Headers to identify the scraper
HEADERS = {
    "User-Agent": "EducationalWebScraper/1.0"
}

# Store extracted quotes
all_quotes = []

# Function to scrape quotes
def scrape_quotes():

    page_number = 1

    while True:

        url = f"{BASE_URL}page/{page_number}/"

        print(f"\nScraping page {page_number}...")

        try:
            # Send HTTP request
            response = requests.get(
                url,
                headers=HEADERS,
                timeout=10
            )

            # Check HTTP status
            response.raise_for_status()

            # Parse HTML content
            soup = BeautifulSoup(
                response.text,
                "html.parser"
            )

            # Find all quote containers
            quotes = soup.select("div.quote")

            # Stop if no quotes are available
            if not quotes:
                print("No more quotes found.")
                break

            # Extract quote information
            for item in quotes:

                quote_element = item.select_one("span.text")
                author_element = item.select_one("small.author")

                # Check missing elements
                if quote_element is None or author_element is None:
                    continue

                quote_text = quote_element.get_text(strip=True)
                author_name = author_element.get_text(strip=True)

                # Extract tags
                tag_elements = item.select("a.tag")

                tags = [
                    tag.get_text(strip=True)
                    for tag in tag_elements
                ]

                # Store data
                quote_data = {
                    "quote": quote_text,
                    "author": author_name,
                    "tags": tags
                }

                all_quotes.append(quote_data)

                print(f"Quote: {quote_text}")
                print(f"Author: {author_name}")
                print("-" * 50)

            # Move to next page
            page_number += 1

            # Wait before next request
            time.sleep(1)

        except requests.exceptions.Timeout:
            print("Request timed out.")
            break

        except requests.exceptions.HTTPError as error:
            print("HTTP Error:", error)
            break

        except requests.exceptions.RequestException as error:
            print("Request failed:", error)
            break

        except Exception as error:
            print("Unexpected error:", error)
            break


# Function to save data as JSON
def save_to_json():

    try:
        with open("quotes.json", "w", encoding="utf-8") as file:

            json.dump(
                all_quotes,
                file,
                indent=4,
                ensure_ascii=False
            )

        print("\nData successfully saved to quotes.json")

    except OSError as error:
        print("File saving error:", error)


# Function to display first 20 records
def display_records():

    print("\nFIRST 20 EXTRACTED QUOTES")
    print("=" * 60)

    for index, quote in enumerate(all_quotes[:20], start=1):

        print(f"\nRecord {index}")
        print("Quote:", quote["quote"])
        print("Author:", quote["author"])
        print("Tags:", ", ".join(quote["tags"]))


# Main function
def main():

    print("=" * 50)
    print("     WEB SCRAPER - QUOTES COLLECTION")
    print("=" * 50)

    scrape_quotes()

    if all_quotes:
        save_to_json()
        display_records()

        print("\nTotal quotes extracted:", len(all_quotes))

    else:
        print("No quotes were extracted.")


# Program execution
if __name__ == "__main__":
    main()
