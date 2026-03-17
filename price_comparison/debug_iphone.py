import requests
from bs4 import BeautifulSoup
import re

headers = {
    'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120.0.0.0 Safari/537.36',
    'Accept-Language': 'en-US,en;q=0.9',
    'Accept': 'text/html,application/xhtml+xml,application/xml;q=0.9,*/*;q=0.8',
}

search_url = "https://www.amazon.in/s?k=iphone"
response = requests.get(search_url, headers=headers, timeout=10)
soup = BeautifulSoup(response.content, 'html.parser')

product_items = soup.find_all('div', {'data-component-type': 's-search-result'})[:2]

for idx, item in enumerate(product_items):
    print(f"\n=== Product {idx+1} ===")
    h2 = item.find('h2')
    if h2:
        span = h2.find('span')
        if span:
            title = span.get_text(strip=True)
            print(f"Title: {title[:80]}")
    
    all_text = item.get_text(strip=True)
    
    # Look for all mentions of prices
    print("\n--- Searching for INR patterns ---")
    inr_pattern1 = re.search(r'INR[\s]?([\d,]+\.?\d*)', all_text)
    if inr_pattern1:
        print(f"Pattern 1 (INR with space): {inr_pattern1.group(0)}")
    
    inr_pattern2 = re.search(r'INR([\d,]+)', all_text)
    if inr_pattern2:
        print(f"Pattern 2 (INR no space): {inr_pattern2.group(0)}")
    
    if not inr_pattern1 and not inr_pattern2:
        print("No INR pattern found")
        # Show snippets with numbers
        print("\n--- All text segments with numbers ---")
        for match in re.finditer(r'[^,.\s]*[\d,]+[^,.\s]*', all_text):
            text = match.group(0)
            if len(text) < 100:
                print(f"  {text}")
    
    # Look for links
    print("\n--- Product links ---")
    for a in item.find_all('a'):
        href = a.get('href')
        if href and '/dp/' in href:
            print(f"Found /dp/ link: {href[:80]}")
