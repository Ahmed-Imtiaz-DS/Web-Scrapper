"""
E-Commerce Scraper Main Entry Point

This module orchestrates the entire web scraping workflow:
1. Discovers categories and subcategories from the target site
2. Follows pagination to collect all product links
3. Scrapes product detail pages to extract rich data
4. Deduplicates and cleans the data
5. Exports to CSV files
"""

import sys
from pathlib import Path

# Add src directory to path for imports
sys.path.insert(0, str(Path(__file__).parent))

from scraper.crawler import discover_categories, get_all_products_from_subcategory
from scraper.exporters import export_results

def main():
    """Main scraper workflow"""
    print("=" * 60)
    print("E-Commerce Scraper Starting")
    print("=" * 60)
    
    # Step 1: Discover all categories and subcategories
    print("\n[Step 1] Discovering categories and subcategories...")
    categories = discover_categories()
    
    if not categories:
        print("ERROR: No categories found. Aborting.")
        return
    
    print(f"\n[OK] Found {len(categories)} subcategories total.\n")
    
    all_products = []
    
    # Step 2: Loop through each subcategory and scrape products
    print("[Step 2] Scraping products from each subcategory...")
    for idx, cat in enumerate(categories, 1):
        category = cat['category']
        subcategory = cat['subcategory']
        url = cat['url']
        
        print(f"\n({idx}/{len(categories)}) Scraping: {category} > {subcategory}")
        try:
            products = get_all_products_from_subcategory(url, category, subcategory)
            all_products.extend(products)
            print(f"  [OK] Collected {len(products)} products")
        except Exception as e:
            print(f"  [ERROR] Error scraping {category} > {subcategory}: {e}")
            continue
    
    # Step 3: Export to CSVs
    print(f"\n[Step 3] Processing and exporting data...")
    print(f"Total products collected: {len(all_products)}")
    
    if all_products:
        export_results(all_products)
        print("\n" + "=" * 60)
        print("[OK] Scraping complete! Check the /data folder.")
        print("=" * 60)
    else:
        print("\n[ERROR] No products were scraped. Check for errors above.")

if __name__ == "__main__":
    main()