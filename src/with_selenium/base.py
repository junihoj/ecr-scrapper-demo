import logging
from selenium.webdriver.common.by import By
import undetected_chromedriver as uc
from .helpers.initialize_driver import get_driver as initialize_driver, get_non_uc_driver
from .helpers.helpers_functions import get_element_attr_by_xpath, get_element_text_by_xpath

from selenium.webdriver.remote.webelement import WebElement
from src.constants.enums import Website
class BASE_SELENIUM:
    def __init__(self, website:Website) -> None:
        self.driver=None
        logging.basicConfig(level=logging.INFO, format='%(asctime)s | %(levelname)s | %(message)s')
        self.logger = logging.getLogger(website.name)
    def get_driver(self, proxy=None | str):
        
        if(proxy):
            selected_proxy = self.get_proxy(proxy)
        return initialize_driver(proxy=selected_proxy)

    def get_proxy(self, name):
        return None
    
    @staticmethod
    def get_element_text_by_xpath(driver:uc.Chrome | WebElement, xpath:str):
        return get_element_text_by_xpath(driver, xpath)

    @staticmethod  
    def get_element_attr_by_xpath( driver:uc.Chrome | WebElement, xpath:str, attr:str):
        return get_element_attr_by_xpath(driver, xpath, attr)
    
    def get_non_uc_driver(self, proxy=None | str):
        return get_non_uc_driver(proxy=proxy)

    def getLogger(self):
        return self.logger
    
    def close_driver(self, driver:uc.Chrome=None):
        if(driver is None):
            self.driver.quit()
            return
        else:
            driver.quit()
    
    # def close_driver(self, driver:uc.Chrome):
    #     driver.quit()
    
    