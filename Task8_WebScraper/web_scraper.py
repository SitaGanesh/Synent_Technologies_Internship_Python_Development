
import requests
from bs4 import BeautifulSoup
import csv

# Website URL
url = "https://books.toscrape.com/"

try:
    # Step 1: Send request to website
    response = requests.get(url, timeout=10)

    # Check if request was successful
    response.raise_for_status()

    # Step 2: Parse HTML content
    soup = BeautifulSoup(response.text, "html.parser")

    # Step 3: Find all product containers
    books = soup.find_all("article", class_="product_pod")

    # Store extracted data
    book_data = []

    # Step 4: Extract book details
    for book in books:

        # Extract book title
        title = book.h3.a["title"]

        # Extract book price
        price = book.find("p", class_="price_color").text

        # Extract availability
        availability = book.find(
            "p", class_="instock availability"
        ).text.strip()

        # Store in dictionary
        book_info = {
            "Title": title,
            "Price": price,
            "Availability": availability
        }

        book_data.append(book_info)

    # Step 5: Display extracted data
    print("===== SCRAPED BOOK DATA =====")

    for book in book_data:
        print("\nTitle:", book["Title"])
        print("Price:", book["Price"])
        print("Availability:", book["Availability"])

    # Step 6: Save data into CSV file
    with open("Task8_WebScraper/books.csv", "w", newline="", encoding="utf-8") as file:

        fieldnames = ["Title", "Price", "Availability"]

        writer = csv.DictWriter(
            file,
            fieldnames=fieldnames
        )

        writer.writeheader()
        writer.writerows(book_data)

    print("\nTotal books scraped:", len(book_data))
    print("Data saved successfully in books.csv")

except requests.exceptions.RequestException as error:
    print("Website request failed:", error)

except Exception as error:
    print("Something went wrong:", error)
