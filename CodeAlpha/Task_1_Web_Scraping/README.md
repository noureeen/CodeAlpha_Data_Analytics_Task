# E-Commerce Data Scraper

### Project Overview
This project is a web scraping tool built to extract product information from **Books to Scrape**, a dedicated sandbox for testing scraping logic. The script iterates through multiple pages of the catalogue to collect book titles, pricing, ratings, and availability status.

This task was completed as part of the **CodeAlpha Data Analytics Internship (Task 1)**.

### Features
*   **Pagination Handling:** Automatically detects the "Next" button to scrape data across multiple pages continuously.
*   **Data Extraction:** Parses HTML structure using `BeautifulSoup` to extract key product details nested within tags.
*   **Structured Output:** Converts the raw data into a clean CSV dataset using `Pandas`.
*   **Robustness:** Designed to handle standard e-commerce layouts (Product Pods) without getting blocked.

### Technologies Used
*   **Python**
*   **BeautifulSoup (bs4)**
*   **Requests**
*   **Pandas**

### Data Extracted
The script generates a dataset with the following columns:
1.  **Title:** Full name of the book.
2.  **Price:** Cost in GBP (£).
3.  **Rating:** Star rating (One to Five).
4.  **Availability:** Stock status (e.g., In Stock).

### How to Run
1.  Install dependencies:
    ```bash
    pip install requests beautifulsoup4 pandas
    ```
2.  Run the script:
    ```bash
    python books_scraper.py
    ```
3.  **Output:** A file named **`books_dataset.csv`** will be generated.

---
