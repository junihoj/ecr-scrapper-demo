from src.constants.enums import Website
def run(website:Website):
    if(website==Website.INDEED):
        from .scrappers.indeed.scrapper import main
        main()
    elif(website==Website.KFC):
        from .scrappers.kfc.scrapper import main
        main()
    elif(website==Website.JORA):
        from .scrappers.jora.scrapper import main
        main()