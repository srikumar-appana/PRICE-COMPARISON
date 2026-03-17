from selenium import webdriver
from selenium.webdriver.chrome.options import Options
from selenium.webdriver.common.by import By
from webdriver_manager.chrome import ChromeDriverManager
import time

def get_amazon_products_selenium(query, max_results=5):
    options = Options()
    options.add_argument('--headless')
    options.add_argument('--disable-gpu')
    options.add_argument('--no-sandbox')
    options.add_argument('--window-size=1920,1080')
    driver = webdriver.Chrome(service=webdriver.chrome.service.Service(ChromeDriverManager().install()), options=options)
    products = []
    try:
        search_url = f"https://www.amazon.in/s?k={query.replace(' ', '+')}"
        driver.get(search_url)
        time.sleep(3)
        items = driver.find_elements(By.XPATH, "//div[@data-component-type='s-search-result']")
        for item in items[:max_results]:
            try:
                title_elem = item.find_element(By.XPATH, ".//h2//span")
                title = title_elem.text
                img_elem = item.find_element(By.XPATH, ".//img[contains(@class, 's-image')]")
                img_url = img_elem.get_attribute('src')
                price = "Check Price"
                price_elems = item.find_elements(By.XPATH, ".//span[contains(@class, 'a-price-whole')]")
                if price_elems:
                    price = "₹" + price_elems[0].text.replace(",", "")
                link_elem = item.find_element(By.XPATH, ".//a[contains(@href, '/dp/')]")
                link = link_elem.get_attribute('href')
                products.append({
                    'title': title,
                    'name': title,
                    'price': price,
                    'price_numeric': float(''.join(filter(str.isdigit, price))) if price != "Check Price" else float('inf'),
                    'url': link,
                    'link': link,
                    'image': img_url,
                    'store': 'Amazon',
                    'store_color': '#FF9900'
                })
            except Exception:
                continue
    finally:
        driver.quit()
    return products

if __name__ == "__main__":
    results = get_amazon_products_selenium("iphone")
    for p in results:
        print(p)
