import undetected_chromedriver as uc
from selenium_stealth import stealth
from selenium.webdriver.chrome.service import Service as ChromeService
from selenium.webdriver.chrome.options import Options
from webdriver_manager.chrome import ChromeDriverManager
from selenium import webdriver
from fake_useragent import UserAgent



def get_random_stealth_config():
    """Generates a matching User-Agent and Platform pair."""
    ua = UserAgent(os=['windows', 'macos', 'linux'], browsers=['chrome'])
    random_ua = ua.random
    
    # Map the User-Agent's OS to the correct Navigator platform
    if "Windows" in random_ua:
        platform = "Win32"
    elif "Macintosh" in random_ua:
        platform = "MacIntel"
    else:
        platform = "Linux x86_64"
        
    return random_ua, platform

# --- Usage in your driver setup ---

user_agent, platform = get_random_stealth_config()

def get_driver(proxy=None | str):
    options = uc.ChromeOptions()
    # options.add_argument("--headless")
    # options.add_argument("--no-sandbox")
    # options.add_argument("--disable-dev-shm-usage")
    if proxy:   
        options.add_argument(f'--proxy-server={proxy}')

    driver = uc.Chrome(options=options)
   
    stealth(driver,
            languages=["en-US", "en"],
            vendor="Google Inc.",
            platform="Win32",
            webgl_vendor="Intel Inc.",
            renderer="Intel Iris OpenGL Engine",
            fix_hairline=True)
    
    return driver

def get_non_uc_driver(proxy=None | str):
    options = Options()
    if proxy:  
        options.add_argument("--disable-blink-features=AutomationControlled")
        options.add_experimental_option("excludeSwitches", ["enable-automation"])
        options.add_experimental_option('useAutomationExtension', False) 
        options.add_argument(f'--proxy-server={proxy}')
        
    driver = webdriver.Chrome(service=ChromeService(
    ChromeDriverManager().install(), options=options))
    # user_agent = "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/122.0.0.0 Safari/537.36"
    stealth(driver,
            user_agent=user_agent,
            platform=platform,
            languages=["en-US", "en"],
            vendor="Google Inc.",
            # platform="Win32",
            webgl_vendor="Intel Inc.",
            renderer="Intel Iris OpenGL Engine",
            fix_hairline=True)
    return driver