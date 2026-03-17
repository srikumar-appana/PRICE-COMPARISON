#!/usr/bin/env python
"""
Final comprehensive test of the price comparison scraper
"""
import os
import sys
import django

# Setup Django
sys.path.insert(0, os.path.dirname(__file__))
os.environ.setdefault("DJANGO_SETTINGS_MODULE", "price_comparison.settings")
django.setup()

from productapp.views import get_amazon_products, get_flipkart_products, find_best_price, extract_numeric_price

test_queries = ['iphone', 'vivo t3 5g', 'laptop', 'nike shoes']

print("=" * 70)
print("COMPREHENSIVE PRICE COMPARISON SCRAPER TEST")
print("=" * 70)

for query in test_queries:
    print(f"\n{'='*70}")
    print(f"Search Query: '{query}'")
    print('='*70)
    
    amazon_products = get_amazon_products(query)
    flipkart_products = get_flipkart_products(query)
    
    print(f"\nAmazon: {len(amazon_products)} products found")
    print(f"Flipkart: {len(flipkart_products)} products found")
    
    # Combine and show results
    all_products = amazon_products + flipkart_products
    
    if all_products:
        # Find best price
        all_products = find_best_price(all_products)
        
        # Sort by price
        all_products = sorted(all_products, key=lambda x: x['price_numeric'])
        
        print(f"\nTop 3 Results (sorted by price):")
        for idx, product in enumerate(all_products[:3], 1):
            best_badge = " [BEST PRICE]" if product.get('is_best_price') else ""
            print(f"\n{idx}. {product['name'][:70]}")
            print(f"   Store: {product['store']}")
            print(f"   Price: {product['price']}{best_badge}")
            print(f"   Numeric: {product['price_numeric']}")
            print(f"   Link: {product['link'][:75]}...")
    else:
        print("\nNo products found!")

print(f"\n{'='*70}")
print("TEST COMPLETE")
print('='*70)
