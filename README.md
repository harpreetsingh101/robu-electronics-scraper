# Robu Electronics Scraper

A Python-based web scraper developed for extracting product information from Robu.in.

## Features

- Scrapes product URLs from a Robu product category
- Extracts product details
- Extracts specifications
- Extracts descriptions
- Collects product image URLs
- Downloads product images locally
- Extracts PDF attachment URLs
- Downloads product PDFs
- Extracts text from PDFs
- Saves product data to JSON
- Stores product data in SQLite database

## Current Test

The scraper was tested on the Robu SmartElex Programmer Modules category.

Test result:

- 17 products scraped
- 57 images downloaded
- 17 PDFs downloaded
- 17 PDF texts extracted
- JSON output generated
- SQLite database generated

## Project Structure

```text
roboking_scraper/
│
├── main.py
├── api.py
├── requirements.txt
├── .gitignore
│
├── scrapers/
│   ├── browser.py
│   ├── category_scraper.py
│   └── product_scraper.py
│
├── utils/
│   ├── image_downloader.py
│   ├── pdf_handler.py
│   └── ...
│
├── database/
│
├── data/
│   └── products.json
│
├── config/
│
└── tests/