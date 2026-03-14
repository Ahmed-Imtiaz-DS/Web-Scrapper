import requests
from bs4 import BeautifulSoup
from .utils import resolve_url
from .parsers import parse_product_details

BASE_URL = "https://webscraper.io/test-sites/e-commerce/static"

def get_soup(url):
    try:
        response = requests.get(url, timeout=10)
        return BeautifulSoup(response.text, 'html.parser')
    except Exception as e:
        print(f"Error fetching {url}: {e}")
        return None

def discover_categories():
    """Discover site structure (Requirement 2)"""
    soup = get_soup(BASE_URL)
    structure = []
    if not soup: return structure

    # Find Category links in side menu
    cats = soup.select('ul#side-menu > li > a')[1:]
    for c in cats:
        c_name = c.text.strip()
        c_url = resolve_url(BASE_URL, c.get('href'))
        
        # Find Subcategories
        sub_soup = get_soup(c_url)
        if sub_soup:
            subs = sub_soup.select('ul.nav-second-level li a')
            for s in subs:
                structure.append({
                    "category": c_name,
                    "subcategory": s.text.strip(),
                    "url": resolve_url(BASE_URL, s.get('href'))
                })
    return structure

def get_all_products_from_subcategory(sub_url, category, subcategory):
    """Follows pagination and collects product links (Requirement 1 & 4)"""
    all_data = []
    current_url = sub_url
    page_num = 1
    
    while current_url:
        soup = get_soup(current_url)
        if not soup: break
        
        # Collect product links
        links = soup.select('div.thumbnail a.title')
        for l in links:
            p_url = resolve_url(BASE_URL, l.get('href'))
            p_soup = get_soup(p_url)
            if p_soup:
                # Requirement 3: Detail page scraping
                all_data.append(parse_product_details(p_soup, p_url, category, subcategory, page_num))
        
        # Requirement 1: Pagination Logic
        next_pg = soup.select_one('ul.pagination li a[aria-label="Next »"]')
        current_url = resolve_url(BASE_URL, next_pg.get('href')) if next_pg else None
        page_num += 1
        
    return all_data