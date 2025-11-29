# Food Delivery App Sentiment Analysis

### Project Overview
This project performs a comparative sentiment analysis of major food delivery apps: **Zomato, Swiggy, and UberEats**.
By scraping real-time reviews from the Google Play Store, this tool categorizes user feedback to identify common complaints (e.g., "Late Delivery", "Cold Food") and operational strengths.

This task was completed as part of the **CodeAlpha Data Analytics Internship (Task 4)**.

### Features
*   **Live Review Scraping:** Fetches the latest 600+ reviews directly from the Google Play Store using `google_play_scraper`.
*   **Sentiment Classification:** Uses **VADER (Valence Aware Dictionary and sEntiment Reasoner)** to classify reviews as Positive, Negative, or Neutral.
*   **Automated Issue Tagging:** A custom logic engine that tags reviews with specific issues (e.g., "App Crash", "Pricing", "Driver Behavior") based on keyword patterns.
*   **Competitive Benchmarking:** Visualizes how Zomato compares against Swiggy and UberEats in terms of customer satisfaction.

### Visualizations Generated
The script generates a comprehensive **6-Panel Dashboard** (`sentiment_dashboard.png`) containing:
1.  **Market Sentiment:** Overall Positive vs Negative split.
2.  **App Comparison:** Stacked bar chart showing sentiment per app.
3.  **Rating Distribution:** Analysis of 1-star vs 5-star ratings.
4.  **Top Complaints:** Identifying the biggest pain points (e.g., Late Delivery).
5.  **Word Cloud:** Visual representation of frequently used words.

### Technologies Used
*   **Python**
*   **Google Play Scraper:** For data extraction.
*   **VADER Sentiment:** For NLP scoring.
*   **WordCloud:** For text visualization.
*   **Matplotlib & Seaborn:** For dashboard creation.

### How to Run
1.  Install dependencies:
    ```bash
    pip install pandas matplotlib seaborn google-play-scraper vaderSentiment wordcloud
    ```
2.  Run the script:
    ```bash
    python app_sentiment_analysis.py
    ```
3.  **Output:** The script will save:
    *   `app_sentiment_results.csv` (Raw Data)
    *   `sentiment_dashboard.png` (Visualization)

---
