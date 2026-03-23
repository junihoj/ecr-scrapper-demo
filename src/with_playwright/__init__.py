# from constants.enums import Website
from ..constants.enums import Website


def run(website: Website):
    if(website==Website.INDEED):
        from src.with_selenium.scrappers.indeed import main
        main()
    elif(website==Website.KFC):
        from src.with_playwright.scrappers.kfc import main
        main()
    elif(website==Website.JORA):
        from src.with_playwright.scrappers.jora import main
        main()