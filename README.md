Demo video: [https://your-link-here](https://drive.google.com/file/d/1jEwaOQGtaynyG8H7OfUhhcA5xrSMqsdv/view?usp=sharing)

# Price Scraper → Google Sheets

Scrapes product titles and prices from a website across multiple pages
and sends them to a Google Sheet automatically. No manual copy-paste.

Demo site used: books.toscrape.com (a practice site made for scraping).
Result: 1,000 products across 50 pages, saved to CSV and synced to Google Sheets.

## How it works
1. `scraper.py` loops through all 50 pages, picks out each title and price,
   cleans the price into a number, and saves everything to `prices.csv`.
2. `send_to_sheet.py` reads the CSV and uploads it to a Google Sheet.

## Built with
Python, requests, BeautifulSoup, gspread, Google Sheets API

## Setup
1. Install the libraries:
   ```
   pip install requests beautifulsoup4 gspread
   ```
2. Create a Google Cloud service account, enable the Google Sheets API and
   Google Drive API, and download the key as `creds.json`.
3. Create a Google Sheet named `prices` and share it with the service
   account's email as Editor.
4. Run:
   ```
   python scraper.py
   python send_to_sheet.py
   ```

Note: `creds.json` is private and is not included in this repo.

## Use case
The same pattern works for tracking competitor prices, product listings,
or any website data a business wants in a Google Sheet.
