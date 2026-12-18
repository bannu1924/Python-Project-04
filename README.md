# Web Scraper using Python

## Description
A Python web scraping application that collects quotes, author names, and tags from a public website using Requests and BeautifulSoup.

## Features
- Fetches webpage content using HTTP requests.
- Extracts quotes using BeautifulSoup selectors.
- Collects author names and tags.
- Handles HTTP request errors.
- Saves extracted information into a JSON file.

## Technologies Used
- Python
- Requests
- BeautifulSoup
- JSON

## Data Source
Quotes to Scrape (https://quotes.toscrape.com/)

This is a public practice website designed for learning web scraping.

## How to Run
1. Install Python.
2. Install required libraries:
   pip install requests beautifulsoup4
3. Run:
   python main.py

## Output
Extracts 20 quotes and stores them in quotes.json.