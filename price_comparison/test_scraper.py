#!/usr/bin/env python
"""Test the web scraping functions"""
import os
import sys
import django

# Setup Django
sys.path.insert(0, os.path.dirname(__file__))
os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'price_comparison.settings')
django.setup()

from productapp.views import get_flipkart_products_selenium
from selenium_amazon import get_amazon_products_selenium

def test_scrapers():
    # Test with multiple queries
    test_queries = ['iphone', 'vivo t3 5g', 'laptop', 'nike shoes']
    
    for query in test_queries:
        print(f"\n{'='*60}")
        print(f"Testing query: {query}")
        print('='*60)
        
        # Test Amazon
        print(f"\nAmazon: Searching for '{query}'...")
        amazon_products = get_amazon_products_selenium(query)
        print(f"Found {len(amazon_products)} products from Amazon")
        if amazon_products:
            for i, product in enumerate(amazon_products[:2], 1):
                title = product.get('title', 'Unknown')[:50]
                price = product.get('price', 'N/A')
                url = product.get('url', '#')
                print(f"  {i}. {title}...")
                print(f"     Price: {price}")
                print(f"     Link: {url[:60]}...")
        
        # Test Flipkart
        print(f"\nFlipkart: Searching for '{query}'...")
        flipkart_products = get_flipkart_products_selenium(query)
        print(f"Found {len(flipkart_products)} products from Flipkart")
        if flipkart_products:
            for i, product in enumerate(flipkart_products[:2], 1):
                title = product.get('title', 'Unknown')[:50]
                price = product.get('price', 'N/A')
                url = product.get('url', '#')
                print(f"  {i}. {title}...")
                print(f"     Price: {price}")
                print(f"     Link: {url[:60]}...")

if __name__ == '__main__':
    test_scrapers()
