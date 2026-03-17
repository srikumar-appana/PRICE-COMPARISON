from selenium import webdriver
from selenium.webdriver.chrome.options import Options
from selenium.webdriver.common.by import By
from webdriver_manager.chrome import ChromeDriverManager
import time

def get_flipkart_products_selenium(query, max_results=5):
    options = Options()
    options.add_argument('--headless')
    options.add_argument('--disable-gpu')
    options.add_argument('--no-sandbox')
    options.add_argument('--window-size=1920,1080')
    driver = webdriver.Chrome(service=webdriver.chrome.service.Service(ChromeDriverManager().install()), options=options)
    products = []
    try:
        search_url = f"https://www.flipkart.com/search?q={query.replace(' ', '+')}"
        driver.get(search_url)
        time.sleep(3)

        # Try different selectors for Flipkart product containers
        product_items = []
        selectors = [
            'div[data-id]',  # This seems to work
            'div._1AtVbE',
            'div._2kHmtq',
            'div._4ddWXP',
            'div._1xHGtK'
        ]

        for selector in selectors:
            try:
                items = driver.find_elements(By.CSS_SELECTOR, selector)
                if items:
                    product_items = items[:max_results]
                    print(f"Using selector: {selector}, found {len(items)} items")
                    break
            except:
                continue

        for item in product_items:
            try:
                # Extract title from image alt or link text
                title = ""
                # Try to get title from image alt attribute first
                try:
                    img_elem = item.find_element(By.TAG_NAME, 'img')
                    title = img_elem.get_attribute('alt') or ""
                except:
                    pass

                # If no title from image, try other selectors
                if not title:
                    title_selectors = ['a.s1Q9rs', 'div._4rR01T', 'a.IRpwTa', 'a._2Kn22P']
                    for selector in title_selectors:
                        try:
                            title_elem = item.find_element(By.CSS_SELECTOR, selector)
                            title = title_elem.text.strip()
                            if title:
                                break
                        except:
                            continue

                if not title or len(title) < 3:
                    continue

                # Extract price
                price = "Check Price"
                price_selectors = ['div._30jeq3', 'div._25b18c', 'div._1vC4OE']
                for selector in price_selectors:
                    try:
                        price_elem = item.find_element(By.CSS_SELECTOR, selector)
                        price = price_elem.text.strip()
                        if price:
                            break
                    except:
                        continue

                # Extract link
                product_link = ""
                link_selectors = ['a.s1Q9rs', 'a._1fQZEK', 'a._2UzuFa', 'a._2Kn22P']
                for selector in link_selectors:
                    try:
                        link_elem = item.find_element(By.CSS_SELECTOR, selector)
                        href = link_elem.get_attribute('href')
                        if href:
                            if href.startswith('/'):
                                product_link = "https://www.flipkart.com" + href
                            else:
                                product_link = href
                            break
                    except:
                        continue

                if not product_link:
                    product_link = search_url

                # Extract image
                image = ""
                try:
                    img_elem = item.find_element(By.TAG_NAME, 'img')
                    src = img_elem.get_attribute('src')
                    if src and 'http' in src:
                        image = src
                    else:
                        # Try data-src for lazy loaded images
                        data_src = img_elem.get_attribute('data-src')
                        if data_src and 'http' in data_src:
                            image = data_src
                except:
                    pass

                if title and len(title) > 2:
                    products.append({
                        'title': title[:100],
                        'name': title[:100],
                        'price': price,
                        'price_numeric': float(''.join(filter(str.isdigit, price))) if price != "Check Price" else float('inf'),
                        'url': product_link,
                        'link': product_link,
                        'image': image,
                        'store': 'Flipkart',
                        'store_color': '#1f4d94'
                    })
            except Exception:
                continue

    finally:
        driver.quit()
    return products

if __name__ == "__main__":
    results = get_flipkart_products_selenium("iphone")
    for p in results:
        print(p)
