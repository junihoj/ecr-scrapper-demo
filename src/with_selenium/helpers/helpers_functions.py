import undetected_chromedriver as uc
from selenium.webdriver.common.by import By
from selenium.webdriver.remote.webelement import WebElement
def get_keywords():
    return ["Software Developer", "Data Analysis"]

def get_element_text_by_xpath(driver:uc.Chrome | WebElement, xpath:str):
    try:
        ele = driver.find_element(By.XPATH, xpath)
        return ele.text
    except:
        return None
        
def get_element_attr_by_xpath(driver:uc.Chrome | WebElement, xpath:str, attr:str):
    try:
        ele = driver.find_element(By.XPATH, xpath)
        return ele.get_attribute(attr) 
    except:
        return None