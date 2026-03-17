import requests
from bs4 import BeautifulSoup

headers = {
    'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120.0.0.0 Safari/537.36',
    'Accept-Language': 'en-US,en;q=0.9',
    'Accept': 'text/html,application/xhtml+xml,application/xml;q=0.9,*/*;q=0.8',
}

# Test Amazon
print("========== AMAZON HTML INSPECTION ==========")
url = "https://www.amazon.in/s?k=laptop"
response = requests.get(url, headers=headers, timeout=10)
soup = BeautifulSoup(response.content, 'html.parser')

containers = soup.find_all('div', {'data-component-type': 's-search-result'})
print(f"Found {len(containers)} containers with data-component-type='s-search-result'")

if containers:
    item = containers[0]
    h2 = item.find('h2')
    if h2:
        a = h2.find('a')
        if a:
            print(f"Title found: {a.get_text(strip=True)[:80]}")
    
    # Look for prices
    print("\n--- Elements containing numbers (first 20) ---")
    count = 0
    for elem in item.find_all(['span', 'div']):
        text = elem.get_text(strip=True)
        if any(c.isdigit() for c in text) and len(text) < 100:
            print(f"  {text[:80]}")
            count += 1
            if count >= 20:
                break

print("\n========== FLIPKART INSPECTION ==========")
url = "https://www.flipkart.com/search?q=laptop"
try:
    response = requests.get(url, headers=headers, timeout=10)
    soup = BeautifulSoup(response.content, 'html.parser')
    
    # Check different container selectors
    for selector in ['_1AtVbE', '_2kHmtq', 'tUxRFH', '_3EH6wy', 'col-12-12']:
        containers = soup.find_all('div', class_=selector)
        print(f"Found {len(containers)} divs with class '{selector}'")
        
        if containers and len(containers) > 0:
            item = containers[0]
            print(f"  Sample content: {item.get_text(strip=True)[:100]}")
            break
except Exception as e:
    print(f"Error: {e}")
