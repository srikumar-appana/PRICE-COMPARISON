from selenium_amazon import get_amazon_products_selenium

print("Testing Amazon scraper...")
results = get_amazon_products_selenium('iphone', 3)
print(f'Found {len(results)} products')
for i, p in enumerate(results):
    title = p['title'][:50] + '...' if len(p['title']) > 50 else p['title']
    print(f'{i+1}. {title} - {p["price"]}')