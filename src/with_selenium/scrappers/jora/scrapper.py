import pathlib

# python imports
from concurrent.futures import ThreadPoolExecutor
import threading


#packages imports
# from typing import Any
import undetected_chromedriver as uc
from selenium.webdriver.support.wait import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.common.by import By

# application imports

from src.constants.enums import Website
from src.with_selenium.base import BASE_SELENIUM
from src.with_selenium.helpers.helpers_functions import get_keywords
from .store import JORA_STORE, save_job_data

BASE_DIR = pathlib.Path(__file__).parent.resolve()
thread_local = threading.local()

def get_thread_driver(base_obj: BASE_SELENIUM):
    """Gets the driver assigned to the current thread, or creates one if it doesn't exist."""
    if not hasattr(thread_local, "driver"):
        # This only runs ONCE per worker thread
        print(f"Initializing new driver for thread: {threading.current_thread().name}")
        thread_local.driver = base_obj.get_non_uc_driver()
    return thread_local.driver

def scrape_data(base_obj:BASE_SELENIUM, keyword:str, url:str, country:str)->None:
    driver = get_thread_driver(base_obj)
    logger = base_obj.getLogger() 
    try:
        driver.get(url)
        WebDriverWait(driver, 120).until(
            # EC.presence_of_element_located(
            #     (By.CLASS_NAME, "job-card"))
            EC.presence_of_all_elements_located(
                (By.CSS_SELECTOR, ".job-card.result.organic-job")
            )
        )
        try:
            no_result_xpath = '//div[@class="no-results-container"]'
            driver.find_element(By.XPATH, no_result_xpath)
            print("NO RESULT FOUND FOR KEYWORD ", keyword)
            return 
        except:
            pass

        job_cards_xpath = '//div[contains(@class,"organic-job")]'
        job_cards = driver.find_elements(
                By.XPATH, job_cards_xpath)

        for index, job_card_ in enumerate(job_cards):
        
            job_card = job_cards[index]
            job_title = base_obj.get_element_text_by_xpath(job_card, ".//h2[contains(@class, 'job-title')]") or ""
            company = base_obj.get_element_text_by_xpath(job_card, ".//span[@class='job-company']") or ""   
            location = base_obj.get_element_text_by_xpath(job_card, ".//a[contains(@class, 'job-location')]") or ""
            #(Returns a list of texts like ['Full time', 'Seen'])
            badge_elements = job_card.find_elements(By.XPATH, ".//div[contains(@class, 'badge')]//div[@class='content']")
            badges = [b.text for b in badge_elements if b.text] or []
            abstract_elements = job_card.find_elements(By.XPATH, ".//div[@class='job-abstract']//li")
            abstract = [li.text for li in abstract_elements] 
            rating = base_obj.get_element_text_by_xpath(job_card, ".//span[contains(@class, 'rating')]")
            print(f"Keyword: {keyword} | Country: {country} | Job Title: {job_title} | Company: {company} | Location: {location} | Badges: {badges} | Abstract: {abstract} | Rating: {rating}")

        job = JORA_STORE(title=job_title, company=company, location=location, badges=badges, abstract=abstract, rating=rating)
        return job
    except Exception as e:
        logger.error(f"Thread {threading.current_thread().name} failed for keyword '{keyword}'", exc_info=True)
    
def main():
    all_jobs =[]
    template_urls = {
        #  "au": "https://us.jora.com/j?a=24h&l=United+States&q={}",
        "au": "https://au.jora.com/j?sp=homepage&trigger_source=homepage&q={}"
    }
    base_obj = BASE_SELENIUM(website=Website.JORA)
    # driver = base_obj.get_driver()
    # driver = base_obj.get_non_uc_driver()
    for country in template_urls:
        keywords = get_keywords()
        with ThreadPoolExecutor(max_workers=5) as executor:
            try:
                # for keyword in keywords:
                #     print(f"Scraping {keyword} in {country}")
                #     url = template_urls[country].format(keyword.replace(" ", "+" ))
                #     executor.submit(scrape_data, base_obj, keyword, url, country)
                futures = [executor.submit(scrape_data, base_obj, keyword, url, country) for keyword in keywords for url in template_urls.values()]
                for future in futures:
                    job = future.result()
                    if job:
                        all_jobs.append(job)
            finally:
                executor.shutdown(wait=True)

        save_job_data(all_jobs, f"{BASE_DIR}/jora_jobs_{country}")
        


def cleanup_drivers():
    """logic to close drivers """
    if hasattr(thread_local, "driver"):
        thread_local.driver.quit()


if __name__ == "__main__":
    main()