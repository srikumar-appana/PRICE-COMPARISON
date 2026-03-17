from django.shortcuts import render
from .models import SearchHistory
import requests
from bs4 import BeautifulSoup
import re
from selenium_amazon import get_amazon_products_selenium
from selenium_flipkart import get_flipkart_products_selenium


def get_amazon_products(query):
    return get_amazon_products_selenium(query)


def get_flipkart_products(query):
    return get_flipkart_products_selenium(query)


def extract_numeric_price(price_string):
    """
    Extract numeric value from price string for comparison
    """
    # Remove currency symbols and extract numbers
    numeric = re.sub(r'[^\d.]', '', str(price_string))
    try:
        return float(numeric) if numeric else float('inf')
    except:
        return float('inf')


def find_best_price(products):
    """
    Find the lowest price product and add best_price flag
    """
    if not products:
        return products
    
    min_price = min(p['price_numeric'] for p in products)
    
    for product in products:
        if product['price_numeric'] == min_price:
            product['is_best_price'] = True
        else:
            product['is_best_price'] = False
    
    return products


def home(request):
    """
    Display homepage with search bar
    """
    context = {
        'is_home_page': True
    }
    return render(request, "index.html", context)


def search_product(request):
    """
    Search and scrape products from Amazon and Flipkart
    """
    query = request.GET.get("q", "").strip()
    products = []
    error_message = ""
    amazon_count = 0
    flipkart_count = 0

    if query:
        try:
            # Save search to history
            SearchHistory.objects.create(product_name=query)

            # Scrape from Amazon and Flipkart
            amazon_products = get_amazon_products_selenium(query)
            flipkart_products = get_flipkart_products_selenium(query)
            
            amazon_count = len(amazon_products)
            flipkart_count = len(flipkart_products)
            
            # Combine results
            products = amazon_products + flipkart_products
            
            # Sort by price (lowest first)
            products = sorted(products, key=lambda x: x['price_numeric'])
            
            # Find and mark best price
            products = find_best_price(products)
            
            if not products:
                error_message = f"No products found for '{query}'. Try another search term."

        except requests.exceptions.RequestException:
            error_message = "Connection error. Please check your internet connection."
        except Exception as e:
            error_message = f"An error occurred: {str(e)}"

    context = {
        "products": products,
        "query": query,
        "error_message": error_message,
        "amazon_count": amazon_count,
        "flipkart_count": flipkart_count,
        "total_count": len(products)
    }

    return render(request, "results.html", context)
