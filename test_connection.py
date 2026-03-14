#!/usr/bin/env python
"""Test script to debug website connectivity and structure"""

import requests
from bs4 import BeautifulSoup
from urllib.parse import urljoin
import sys
sys.path.insert(0, '.')

BASE_URL = "https://webscraper.io/test-sites/e-commerce/static"
DOMAIN = "https://webscraper.io"

def resolve_url(base, path):
    """Resolve relative URLs to absolute URLs"""
    if not path:
        return ""
    return urljoin(base, path)

def test_connection():
    print("Testing connection to target website...")
    try:
        response = requests.get(BASE_URL, timeout=10)
        print(f"✓ Connected! Status: {response.status_code}")
        return response.text
    except Exception as e:
        print(f"✗ Connection failed: {e}")
        return None

def test_category_discovery(html):
    print("\nTesting category discovery...")
    soup = BeautifulSoup(html, 'html.parser')
    
    # Debug: Check if side-menu exists
    side_menu = soup.select('ul#side-menu')
    print(f"  Found {len(side_menu)} side-menu elements")
    
    if side_menu:
        cats = soup.select('ul#side-menu > li > a')[1:]  # Skip first (Home)
        print(f"  Found {len(cats)} categories")
        
        for i, cat in enumerate(cats[:3]):
            c_name = cat.text.strip()
            c_href = cat.get('href')
            c_url = resolve_url(BASE_URL, c_href)  # Use urljoin correctly
            print(f"    {i+1}. {c_name}")
            print(f"       href: {c_href}")
            print(f"       resolved: {c_url}")
            
            # Try to fetch category page
            try:
                sub_response = requests.get(c_url, timeout=10)
                sub_soup = BeautifulSoup(sub_response.text, 'html.parser')
                subs = sub_soup.select('ul.nav-second-level li a')
                print(f"       Subcategories found: {len(subs)}")
                for j, sub in enumerate(subs[:3]):
                    sub_name = sub.text.strip()
                    sub_href = sub.get('href')
                    sub_url = resolve_url(BASE_URL, sub_href)
                    print(f"         {j+1}. {sub_name} -> {sub_href}")
                    print(f"            resolved: {sub_url}")
            except Exception as e:
                print(f"       Error fetching: {e}")

if __name__ == "__main__":
    html = test_connection()
    if html:
        test_category_discovery(html)
    else:
        print("Cannot continue without connection")

