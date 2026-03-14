from scraper.crawler import discover_categories, get_all_products_from_subcategory
from scraper.exporters import export_results

def main():
    print("Starting Scraper...")
    
    # 1. Discover all categories and subcategories
    categories = discover_categories()
    print(f"Found {len(categories)} subcategories.")
    
    all_products = []
    
    # 2. Loop through each subcategory and scrape products
    for cat in categories:
        print(f"Scraping: {cat['category']} -> {cat['subcategory']}")
        products = get_all_products_from_subcategory(cat['url'], cat['category'], cat['subcategory'])
        all_products.extend(products)
    
    # 3. Export to CSVs
    print(f"Scraping complete. Found {len(all_products)} items. Exporting...")
    export_results(all_products)
    print("Success! Check the /data folder.")

if __name__ == "__main__":
    main()