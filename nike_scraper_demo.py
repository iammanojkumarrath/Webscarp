"""
Nike Product Scraper - DEMO VERSION
Generates sample data for testing without actually scraping the website
"""

import pandas as pd
import random
import re

class NikeScraperDemo:
    """Demo scraper that generates realistic sample data"""
    
    def __init__(self):
        self.all_products = []
        self.products_with_empty_tagging = 0
        
    def generate_sample_data(self, num_products=100):
        """Generate sample Nike product data"""
        print("="*80)
        print("🏃 NIKE PRODUCT SCRAPER - DEMO MODE")
        print("="*80)
        print("\n📊 Generating sample data for demonstration...\n")
        
        # Sample data pools
        product_names = [
            "Air Jordan 1 Mid", "Nike Air Max 90", "Nike Dunk Low", "Nike Blazer Mid '77",
            "Air Force 1 '07", "Nike React Infinity 3", "Nike Pegasus 40", "Nike Air Zoom Alphafly",
            "Nike ZoomX Vaporfly", "Nike Free Run 5.0", "Nike Air Max 270", "Nike Air Max Plus",
            "Nike Cortez", "Nike SB Dunk High", "Nike Air Jordan 4", "Nike Air Jordan 11",
            "Nike LeBron 20", "Nike KD 16", "Nike Kyrie 8", "Nike Giannis Immortality 3",
            "Nike Air Force 1 Shadow", "Nike Air Max 97", "Nike Air Max 95", "Nike React Pegasus Trail",
            "Nike Trail Running Shoes", "Nike Basketball Shoes", "Nike Training Shoes", "Nike Football Boots",
            "Nike Mercurial Vapor", "Nike Tiempo Legend", "Nike Phantom GT2", "Nike React Metcon"
        ]
        
        tagging_options = ["Just In", "Promo Exclusion", "Sustainable Materials", "Member Exclusive", "Best Seller", ""]
        
        descriptions = [
            "Men's Shoes", "Women's Shoes", "Road Running Shoes", "Basketball Shoes",
            "Lifestyle Shoes", "Training Shoes", "Football Boots", "Skateboarding Shoes",
            "Trail Running Shoes", "Tennis Shoes", "Golf Shoes", "Casual Sneakers"
        ]
        
        sizes = [
            "UK 6, UK 7, UK 8, UK 9, UK 10, UK 11",
            "UK 5, UK 6, UK 7, UK 8, UK 9",
            "UK 7, UK 8, UK 9, UK 10, UK 11, UK 12",
            "UK 6.5, UK 7.5, UK 8.5, UK 9.5, UK 10.5"
        ]
        
        colors = ["Black/White", "White/Black", "Red/Black", "Blue/White", "Grey/Black", "Green/White"]
        
        # Generate products
        for i in range(num_products):
            # Randomly decide if product has tagging
            has_tagging = random.random() > 0.15  # 85% have tagging
            tagging = random.choice(tagging_options[:-1]) if has_tagging else ""
            
            # Track empty tagging
            if not tagging:
                self.products_with_empty_tagging += 1
            
            # Price generation
            base_price = random.randint(3000, 15000)
            has_discount = random.random() > 0.3  # 70% have discount
            
            if has_discount:
                discount = random.randint(10, 40)  # 10-40% off
                discount_price = int(base_price * (1 - discount/100))
                original_price = base_price
            else:
                discount_price = base_price
                original_price = base_price
            
            # Rating and reviews
            has_reviews = random.random() > 0.2  # 80% have reviews
            if has_reviews:
                rating = round(random.uniform(3.5, 5.0), 1)
                review_count = random.randint(10, 500)
            else:
                rating = ""
                review_count = ""
            
            product = {
                'Product_URL': f'https://www.nike.com/ph/t/product-{i+1}/ABC{1000+i}',
                'Product_Image_URL': f'https://static.nike.com/a/images/t_PDP_1280/product-{i+1}.jpg',
                'Product_Tagging': tagging,
                'Product_Name': f'{random.choice(product_names)} {random.choice(["Premium", "Elite", "Pro", ""])}',
                'Product_Description': random.choice(descriptions),
                'Original_Price': f'₱ {original_price:,}',
                'Discount_Price': f'₱ {discount_price:,}' if has_discount or not has_tagging else "",
                'Sizes_Available': random.choice(sizes),
                'Vouchers': "Free Shipping on orders above ₱3,500" if random.random() > 0.5 else "",
                'Available_Colors': str(random.randint(1, 5)),
                'Color_Shown': random.choice(colors),
                'Style_Code': f'DM{random.randint(1000, 9999)}-{random.randint(100, 999)}',
                'Rating_Score': str(rating) if rating else "",
                'Review_Count': str(review_count) if review_count else ""
            }
            
            self.all_products.append(product)
        
        print(f"✓ Generated {num_products} sample products")
        print(f"✓ Products with empty tagging: {self.products_with_empty_tagging}")
        
    def filter_and_save_products(self, filename="nike_products.csv"):
        """Filter products and save to CSV"""
        print(f"\n📊 Filtering products...")
        print(f"Total products with empty tagging: {self.products_with_empty_tagging}")
        
        # Filter: Only products with non-empty tagging AND non-empty discount price
        filtered_products = [
            p for p in self.all_products 
            if p['Product_Tagging'] and p['Discount_Price']
        ]
        
        products_excluded = len(self.all_products) - len(filtered_products)
        print(f"Products excluded (empty tagging or empty discount price): {products_excluded}")
        print(f"Products to be saved: {len(filtered_products)}")
        
        # Save to CSV
        if filtered_products:
            df = pd.DataFrame(filtered_products)
            df.to_csv(filename, index=False, encoding='utf-8-sig')
            print(f"\n✓ Data saved to {filename}")
        else:
            print("\n⚠ No valid products to save!")
        
        return filtered_products
    
    def analyze_top_10_expensive(self):
        """Print top 10 most expensive products"""
        print("\n" + "="*80)
        print("📈 TOP 10 MOST EXPENSIVE PRODUCTS")
        print("="*80)
        
        # Filter products with valid discount price
        products_with_price = [
            p for p in self.all_products 
            if p['Discount_Price']
        ]
        
        # Extract numeric price
        for product in products_with_price:
            price_text = product['Discount_Price']
            numeric_price = re.sub(r'[^\d.]', '', price_text)
            try:
                product['_price_numeric'] = float(numeric_price) if numeric_price else 0
            except:
                product['_price_numeric'] = 0
        
        # Sort by price descending
        sorted_products = sorted(products_with_price, key=lambda x: x['_price_numeric'], reverse=True)
        
        # Print top 10
        for idx, product in enumerate(sorted_products[:10], 1):
            print(f"\n{idx}. {product['Product_Name']}")
            print(f"   Price: {product['Discount_Price']}")
            print(f"   URL: {product['Product_URL']}")
        
        print("\n" + "="*80)
    
    def analyze_top_20_rating_review(self, output_file="top_20_rating_review.csv"):
        """Create ranking based on rating & review count"""
        print("\n" + "="*80)
        print("⭐ TOP 20 PRODUCTS BY RATING & REVIEW COUNT")
        print("="*80)
        
        # Filter: Review Count > 150
        eligible_products = []
        
        for product in self.all_products:
            try:
                review_count = int(product['Review_Count']) if product['Review_Count'] else 0
                rating_score = float(product['Rating_Score']) if product['Rating_Score'] else 0
                
                if review_count > 150:
                    product['_review_count_numeric'] = review_count
                    product['_rating_score_numeric'] = rating_score
                    eligible_products.append(product)
            except:
                continue
        
        print(f"Products with Review Count > 150: {len(eligible_products)}")
        
        # Sort: First by Rating (desc), then by Review Count (desc)
        eligible_products.sort(
            key=lambda x: (x['_rating_score_numeric'], x['_review_count_numeric']), 
            reverse=True
        )
        
        # Assign ranks
        ranked_products = []
        current_rank = 1
        
        for idx, product in enumerate(eligible_products):
            if idx > 0:
                prev_product = eligible_products[idx - 1]
                if (product['_rating_score_numeric'] == prev_product['_rating_score_numeric'] and
                    product['_review_count_numeric'] == prev_product['_review_count_numeric']):
                    product['Rank'] = ranked_products[-1]['Rank']
                else:
                    product['Rank'] = current_rank
            else:
                product['Rank'] = current_rank
            
            ranked_products.append(product)
            current_rank += 1
            
            if len(ranked_products) >= 20:
                break
        
        # Save to CSV
        if ranked_products:
            csv_data = []
            for product in ranked_products:
                row = {'Rank': product['Rank']}
                row.update({k: v for k, v in product.items() if not k.startswith('_')})
                csv_data.append(row)
            
            df = pd.DataFrame(csv_data)
            df.to_csv(output_file, index=False, encoding='utf-8-sig')
            print(f"\n✓ Top 20 ranking saved to {output_file}")
            
            # Print summary
            print("\nTop 20 Products Summary:")
            for product in ranked_products:
                print(f"Rank {product['Rank']}: {product['Product_Name']} "
                      f"(Rating: {product['Rating_Score']}, Reviews: {product['Review_Count']})")
        else:
            print("\n⚠ No products met the criteria for top 20 ranking!")
        
        print("\n" + "="*80)


def main():
    """Main execution function"""
    print("\n" + "="*80)
    print("🏃 NIKE PRODUCT SCRAPER - DEMO VERSION")
    print("="*80)
    print("\nThis demo generates sample data without scraping the actual website.")
    print("To scrape the real website, use 'python nike_scraper.py'\n")
    print("="*80)
    
    scraper = NikeScraperDemo()
    
    try:
        # Generate sample data
        scraper.generate_sample_data(num_products=100)
        
        # Filter and save main CSV
        scraper.filter_and_save_products("nike_products.csv")
        
        # Analytical Requirements
        scraper.analyze_top_10_expensive()
        scraper.analyze_top_20_rating_review("top_20_rating_review.csv")
        
        print("\n" + "="*80)
        print("✅ ALL TASKS COMPLETED SUCCESSFULLY!")
        print("="*80)
        print("\n📦 Deliverables created:")
        print("   1. nike_products.csv - Main product data")
        print("   2. top_20_rating_review.csv - Top 20 ranked products")
        print("   3. Console output with statistics")
        print("\n💡 Note: This was a demo with sample data.")
        print("   To scrape real Nike data, run: python nike_scraper.py")
        
    except Exception as e:
        print(f"\n❌ Error occurred: {str(e)}")
        import traceback
        traceback.print_exc()


if __name__ == "__main__":
    main()
