# ECR Web Scraper

## Project Overview
This project is an automated web scraping tool designed to extract data from various websites. While designed to support scraping sources like **Indeed**, **Jora**, and **KFC** using either **Selenium** or **Playwright**, please note:

> **IMPORTANT:** Currently, only the **Jora** scraper using the **Selenium** engine is implemented.

## Architecture & Approach
The application is structured to be modular and scalable, cleanly separating the logic based on the underlying scraper engine being used. It utilizes a central entry point which parses user arguments and dynamically delegates the scraping task to the correct module.

### Folder Structure
```text
ecr-scrape-selenium/
├── src/
│   ├── __main__.py          # Entry point of the application
│   ├── __init__.py          # Argument parsing and engine routing logic
│   ├── constants/           # Shared enumerations and constants (e.g., supported websites)
│   ├── with_playwright/     # Playwright-specific implementation
│   │   ├── base.py          # Base Playwright scraper configuration
│   │   ├── scrappers/       # Site-specific scraping logic using Playwright
│   │   └── helpers/         # Utility functions for Playwright
│   └── with_selenium/       # Selenium-specific implementation
│       ├── base.py          # Base Selenium scraper configuration
│       ├── patch_uc.py      # Undetected-chromedriver patches for evasion
│       ├── scrappers/       # Site-specific scraping logic using Selenium
│       └── helpers/         # Utility functions for Selenium
├── requirements.txt         # Project dependencies
└── README.md                # Project documentation
```

### Approach
- **Dynamic Argument Parsing:** Uses `argparse` to accept the target `--website` and the underlying `--scrapper` engine from the command line.
- **Engine Segregation:** Implementations for Selenium and Playwright are cleanly separated (`with_selenium` vs `with_playwright`). Each directory has its own base classes and specific scraper implementations.
- **Bot Evasion:** The `with_selenium` module employs `patch_uc.py` to patch `undetected-chromedriver`, helping the scraper to bypass certain bot detection mechanisms employed by target websites.

## Installation & Setup

### Prerequisites
- Python 3.8+
- Depending on the engine you use, you may need corresponding browsers installed.

### Cloning the Project
```bash
git clone <repository_url>
cd ecr-scrape-selenium
```

### Creating a Virtual Environment
It is highly recommended to use a virtual environment to manage dependencies locally.

**On Windows:**
```cmd
python -m venv venv
venv\Scripts\activate
```

**On macOS/Linux:**
```bash
python3 -m venv venv
source venv/bin/activate
```

### Installing Dependencies
```bash
pip install -r requirements.txt
```

*(If you chose to use Playwright, you may also need to install Playwright browser binaries independently via `playwright install`)*.

## How to Run The Project

To run the project, execute the `src` module using Python from the project's root directory. You must specify both the target website and the scraper engine to use.

**Usage:**
```bash
python -m src --website <website_name> --scrapper <engine_name>
```

**Arguments:**
- `--website` (or `-w`): The target website to scrape. Options are: `indeed`, `kfc`, or `jora`.
- `--scrapper` (or `-s`): The scraping engine to use. Options are: `playwright` or `selenium`.

**Examples:**

1. Scrape **Indeed** using the **Selenium** engine:
```bash
python -m src --website indeed --scrapper selenium
```

2. Scrape **Jora** using the **Playwright** engine:
```bash
python -m src -w jora -s playwright
```