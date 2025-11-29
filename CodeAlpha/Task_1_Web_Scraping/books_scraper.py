import requests
from bs4 import BeautifulSoup
import pandas as pd
import time
import os

BASE_URL = "http://books.toscrape.com/catalogue/"
START_URL = "http://books.toscrape.com/catalogue/page-1.html"
HEADERS = {"User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64)"}
MAX_PAGES = 5 

books = []
current_url = START_URL

print(f"--- Starting Scraper ({MAX_PAGES} pages) ---")

for i in range(1, MAX_PAGES + 1):
    print(f"Scraping Page {i}...")
    
    try:
        response = requests.get(current_url, headers=HEADERS, timeout=10)
        soup = BeautifulSoup(response.text, "html.parser")
        shelf = soup.find_all("article", class_="product_pod")
        
        for book in shelf:
            title = book.h3.a["title"]        
            price = book.find("p", class_="price_color").text.strip()
            rating_class = book.find("p", class_="star-rating")["class"]
            rating = rating_class[1] if len(rating_class) > 1 else "Unknown"
            
            stock = book.find("p", class_="instock availability").text.strip()
            
            books.append({
                "Title": title,
                "Price": price,
                "Rating": rating,
                "Availability": stock
            })

        next_btn = soup.find("li", class_="next")
        if next_btn:
            next_page_url = next_btn.a["href"]
            current_url = BASE_URL + next_page_url
            time.sleep(1) 
        else:
            break
            
    except Exception as e:
        print(f"Error on page {i}: {e}")
        break

script_dir = os.path.dirname(os.path.abspath(__file__))
file_path = os.path.join(script_dir, "books_dataset.csv")

df = pd.DataFrame(books)
df.to_csv(file_path, index=False)

print(f"FINISHED! Scraped {len(df)} books.")
print(f"Data saved to: {file_path}")
