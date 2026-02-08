# YallaKora Matches Scraper ⚽🐍

An automated web scraping tool built with Python to extract football match data from YallaKora. This project follows Object-Oriented Programming (OOP) principles to provide a clean, maintainable, and scalable codebase.

## 🚀 Features
- **Dynamic Date Input:** Scrapes matches for any specific date provided by the user.
- **Data Extracted:** Tournament name, Team A, Team B, Match Result, and Score.
- **Robust Headers:** Uses `fake-useragent` and custom headers to bypass basic anti-scraping mechanisms.
- **Export to CSV:** Saves the final data into a structured CSV file with `utf-8-sig` encoding (Excel-friendly Arabic support).
- **OOP Architecture:** Organized into a class structure (`KoraScraper`) for better modularity.

## 🛠️ Tech Stack
- **Language:** Python 3.x
- **Libraries:** - `BeautifulSoup4`: For parsing HTML content.
  - `Requests`: For handling HTTP requests.
  - `Fake-UserAgent`: To simulate real browser headers.
  - `CSV`: For data storage and organization.

## 📂 Project Structure
```text
├── YallaKoraScraper.py   # Main Python script
├── YallaKora.csv         # Sample output file
└── README.md             # Project documentation