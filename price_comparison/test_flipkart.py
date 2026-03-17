from selenium_flipkart import get_flipkart_products_selenium

print('Testing Flipkart Selenium scraper...')
results = get_flipkart_products_selenium('iphone')
print(f'Found {len(results)} products')

for i, p in enumerate(results[:3], 1):
    title = p['title'][:50] + '...' if len(p['title']) > 50 else p['title']
    image = p['image'][:50] + '...' if p['image'] and len(p['image']) > 50 else (p['image'] or 'No image')
    print(f'{i}. {title}')
    print(f'   Price: {p["price"]}')
    print(f'   Image: {image}')
    print()