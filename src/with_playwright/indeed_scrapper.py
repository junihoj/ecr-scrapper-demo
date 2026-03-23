import asyncio
from playwright.async_api import async_playwright

async def scrape_page(browser, url):
    # Creating a new context for each task is a best practice
    context = await browser.new_context()
    page = await context.new_page()
    
    await page.goto(url)
    title = await page.title()
    print(f"Scraped: {title}")
    
    await context.close()

async def main():
    async with async_playwright() as p:
        browser = await p.chromium.launch(headless=False, slow_mo=500)
        
        urls = ["https://example.com", "https://python.org", "https://playwright.dev"]
        
        # Run all scraping tasks at once
        tasks = [scrape_page(browser, url) for url in urls]
        await asyncio.gather(*tasks)
        await browser.close()

if __name__ == "__main__":
    asyncio.run(main())
