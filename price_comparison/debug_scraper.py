import requests
from bs4 import BeautifulSoup
import re

def extract_numeric_price(price_string):
    """Convert price string to numeric value"""
    try:
        # Remove all non-numeric characters except decimal point  
        numeric = re.sub(r'[^\d.]', '', str(price_string))
        if numeric:
            return float(numeric)
        return float('inf')
    except:
        return float('inf')

headers = {
    'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120.0.0.0 Safari/537.36',
    'Accept-Language': 'en-US,en;q=0.9',
    'Accept': 'text/html,application/xhtml+xml,application/xml;q=0.9,*/*;q=0.8',
    'Accept-Encoding': 'gzip, deflate, br',
    'DNT': '1',
    'Connection': 'keep-alive',
    'Upgrade-Insecure-Requests': '1',
    'Sec-Fetch-Dest': 'document',
    'Sec-Fetch-Mode': 'navigate',
    'Sec-Fetch-Site': 'none',
    'Sec-Fetch-User': '?1',
    'Cache-Control': 'max-age=0',
}

search_url = "https://www.amazon.in/s?k=laptop"
print(f"Fetching: {search_url}")

response = requests.get(search_url, headers=headers, timeout=10)
print(f"Response status: {response.status_code}")

soup = BeautifulSoup(response.content, 'html.parser')

product_items = soup.find_all('div', {'data-component-type': 's-search-result'})
print(f"Found {len(product_items)} product containers")

if product_items:
    print("\n=== Checking h2 structure ===")
    for idx, item in enumerate(product_items[:1]):
        h2 = item.find('h2')
        if h2:
            print("\n--- H2 content (first 500 chars) ---")
            print(h2.prettify()[:500])
            
            print("\n--- Looking for title in h2 ---")
            # Try different selectors
            a = h2.find('a')
            print(f"h2.find('a'): {a is not None}")
            
            a = h2.find('span')
            print(f"h2.find('span'): {a is not None}")
            if a:
                print(f"  Content: {a.get_text(strip=True)[:80]}")
            
            # Look for all descendants
            print("\n--- All text content in h2 ---")
            text = h2.get_text(strip=True)
            print(f"Text: {text[:100]}")
            
            # Try looking for a in parent's parent
            print("\n--- Looking in parent elements ---")
            parent = h2.parent
            if parent:
                a = parent.find('a')
                if a:
                    print(f"Found a in parent: {a.get_text(strip=True)[:80]}")

