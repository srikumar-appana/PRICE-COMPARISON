from selenium import webdriver
from selenium.webdriver.chrome.options import Options
from selenium.webdriver.common.by import By
from webdriver_manager.chrome import ChromeDriverManager
import time

def debug_flipkart():
    options = Options()
    options.add_argument('--headless')
    options.add_argument('--disable-gpu')
    options.add_argument('--no-sandbox')
    options.add_argument('--window-size=1920,1080')
    driver = webdriver.Chrome(service=webdriver.chrome.service.Service(ChromeDriverManager().install()), options=options)

    try:
        search_url = "https://www.flipkart.com/search?q=iphone"
        driver.get(search_url)
        time.sleep(5)

        print("Page title:", driver.title)
        print("Current URL:", driver.current_url)

        # Try to find any product-related elements
        selectors_to_try = [
            'div._1AtVbE',
            'div._2kHmtq',
            'div[data-id]',
            'div._4ddWXP',
            'div._1xHGtK',
            'div._13oc-S',
            'div[data-id]',
            'a.s1Q9rs',
            'div._4rR01T'
        ]

        for selector in selectors_to_try:
            try:
                elements = driver.find_elements(By.CSS_SELECTOR, selector)
                print(f"{selector}: Found {len(elements)} elements")
                if len(elements) > 0 and len(elements) <= 10:
                    for i, elem in enumerate(elements[:3]):
                        try:
                            text = elem.text[:100] if elem.text else "No text"
                            print(f"  Element {i+1}: {text}...")
                        except:
                            print(f"  Element {i+1}: Could not get text")
            except Exception as e:
                print(f"{selector}: Error - {e}")

        # Look for images
        try:
            images = driver.find_elements(By.TAG_NAME, 'img')
            print(f"\nTotal images found: {len(images)}")
            for i, img in enumerate(images[:5]):
                src = img.get_attribute('src') or img.get_attribute('data-src') or 'No src'
                alt = img.get_attribute('alt') or 'No alt'
                print(f"  Image {i+1}: {alt} - {src[:50]}...")
        except Exception as e:
            print(f"Error finding images: {e}")

    finally:
        driver.quit()

if __name__ == "__main__":
    debug_flipkart()