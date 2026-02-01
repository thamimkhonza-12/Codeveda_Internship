import requests
from bs4 import BeautifulSoup
import csv


URL = "https://news.ycombinator.com/"


def scrape_headlines():
    try:
        response = requests.get(URL, timeout=10)
        response.raise_for_status()

        soup = BeautifulSoup(response.text, "html.parser")
        headlines = soup.find_all("a", class_="storylink")

        if not headlines:
            print("No headlines found.")
            return

        with open("scraped_data.csv", "w", newline="", encoding="utf-8") as file:
            writer = csv.writer(file)
            writer.writerow(["Headline"])

            for headline in headlines:
                writer.writerow([headline.text.strip()])

        print("✅ Headlines saved to scraped_data.csv")

    except requests.exceptions.RequestException as e:
        print(f"❌ Network error: {e}")
    except Exception as e:
        print(f"❌ An error occurred: {e}")


if __name__ == "__main__":
    scrape_headlines()
