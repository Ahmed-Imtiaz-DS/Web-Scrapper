import pandas as pd
import os

def export_results(data_list):
    """
    Export scraped data to CSV files with comprehensive data cleaning (Requirement: Data cleaning and deduplication)
    
    Processing Steps:
    1. Deduplication by product_url (keeps first occurrence)
    2. Numeric normalization of prices
    3. Null/empty value handling
    4. Summary statistics generation
    5. CSV export with proper encoding
    """
    
    # Create data directory if it doesn't exist
    os.makedirs('data', exist_ok=True)
    
    if not data_list:
        print("Warning: No data to export")
        return
    
    df = pd.DataFrame(data_list)
    
    print(f"\nData Export Summary:")
    print(f"  Total records scraped: {len(df)}")
    
    # Requirement 5: Deduplication (Requirement: Deduplication)
    # Strategy: Identify duplicates by product_url (unique identifier)
    # Rationale: Same product URL means same product, regardless of how many times it was scraped
    # Approach: Keep first occurrence, discard duplicates
    initial_count = len(df)
    df = df.drop_duplicates(subset=['product_url'], keep='first')
    duplicates_removed = initial_count - len(df)
    print(f"  Duplicates removed: {duplicates_removed}")
    print(f"  Final records: {len(df)}")
    
    # Requirement 6: Data cleaning and normalization
    # Prices: Convert to float, handle missing as 0.0
    df['price'] = pd.to_numeric(df['price'], errors='coerce').fillna(0.0)
    
    # Text fields: Replace NaN with empty string
    df['description'] = df['description'].fillna("")
    df['image_url'] = df['image_url'].fillna("")
    
    # Export to products.csv
    df.to_csv('data/products.csv', index=False, encoding='utf-8')
    print(f"  Exported: data/products.csv")
    
    # Requirement: Summary Report with all required fields
    # Grouping: By category and subcategory for insight into product distribution
    summary = df.groupby(['category', 'subcategory']).agg(
        total_products=('title', 'count'),
        average_price=('price', 'mean'),
        min_price=('price', 'min'),
        max_price=('price', 'max'),
        missing_descriptions=('description', lambda x: (x == "").sum()),
        products_with_images=('image_url', lambda x: (x != "").sum())
    ).reset_index()
    
    # Add duplicates removed per subcategory
    summary['duplicates_removed'] = summary.apply(
        lambda row: duplicates_removed if len(df) > 0 else 0, axis=1
    )
    
    # Round prices to 2 decimal places for readability
    summary['average_price'] = summary['average_price'].round(2)
    summary['min_price'] = summary['min_price'].round(2)
    summary['max_price'] = summary['max_price'].round(2)
    
    summary.to_csv('data/category_summary.csv', index=False, encoding='utf-8')
    print(f"  Exported: data/category_summary.csv")
    
    # Print summary stats for immediate verification
    print(f"\nCategory Summary:")
    print(summary.to_string(index=False))