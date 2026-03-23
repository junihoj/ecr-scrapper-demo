import argparse
from src.constants.enums import Website, SCRAPPER
from typing import Protocol

class ScraperArgs(Protocol):
    website: Website
    scrapper: SCRAPPER

def parse_args()-> ScraperArgs:
    parser = argparse.ArgumentParser()
    parser.add_argument("--website", "-w", type=Website, choices=list(Website), required=True, help="Which website do you want to scrape? Options: 'indeed' or 'kfc' or 'jora'")
    parser.add_argument("--scrapper", "-s", type=SCRAPPER, choices=list(SCRAPPER), help="Which scrapper do you want to use? Options: 'playwright' or 'selenium'", required=True)
    args = parser.parse_args()
    return args

def start_scrapping(args: ScraperArgs):

    if(args.scrapper == SCRAPPER.PLAYWRIGHT):
        from .with_playwright import run
        run(args.website)
    elif(args.scrapper == SCRAPPER.SELENIUM):
        from .with_selenium import run
        run(args.website)