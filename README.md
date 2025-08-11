# HackerNews Scraper

A Python web scraper that extracts story titles and URLs from Hacker News across multiple pages and saves the data into an Excel file. This project uses `requests` for HTTP requests, `BeautifulSoup` for HTML parsing, and `pandas` for Excel file creation.

## Features
- Scrapes multiple pages of Hacker News
- Extracts story titles and their links
- Saves the collected data in an Excel file with three columns: Number, Name, and URL
- Automatically stops when no more pages are available

## Installation

```bash
pip install requests beautifulsoup4 pandas openpyxl
