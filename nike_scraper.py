"""
Nike Product Scraper
Scrapes product data from Nike Philippines website with pagination support
"""

import time
import csv
import pandas as pd
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.chrome.options import Options
from selenium.common.exceptions import TimeoutException, NoSuchElementException
from webdriver_manager.chrome import ChromeDriverManager
import re


class NikeScraper:
    """Scraper class for Nike Philippines website"""
    
    def __init__(self, base_url="https://www.nike.com/ph/w"):
        self.base_url = base_url
        self.driver = None
        self.all_products = []
        self.products_with_empty_tagging = 0
        self.products_with_empty_discount = 0
        
    def setup_driver(self):
        """Initialize Chrome WebDriver with appropriate options"""
        chrome_options = Options()
        chrome_options.add_argument('--start-maximized')
        chrome_options.add_argument('--disable-blink-features=AutomationControlled')
        chrome_options.add_argument('--user-agent=Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36')
        # chrome_options.add_argument('--headless')  # Uncomment for headless mode
        
        service = Service(ChromeDriverManager().install())
        self.driver = webdriver.Chrome(service=service, options=chrome_options)
        print("✓ Chrome WebDriver initialized successfully")
        
    def scrape_product_listing_page(self):
        """Scrape all products from listing pages with pagination"""
        print(f"\n🌐 Opening Nike Philippines website: {self.base_url}")
        self.driver.get(self.base_url)
        
        # Wait for page to load
        time.sleep(5)
        
        page_number = 1
        product_urls_set = set()  # To avoid duplicates
        
        while True:
            print(f"\n📄 Scraping page {page_number}...")
            
            try:
                # Wait for product grid to load
                WebDriverWait(self.driver, 20).until(
                    EC.presence_of_element_located((By.CSS_SELECTOR, "div.product-card"))
                )
                
                # Scroll to load lazy-loaded content
                self.scroll_page()
                
                # Find all product cards on current page
                product_cards = self.driver.find_elements(By.CSS_SELECTOR, "div.product-card")
                print(f"Found {len(product_cards)} products on page {page_number}")
                
                # Extract product URLs from current page
                for card in product_cards:
                    try:
                        link_element = card.find_element(By.CSS_SELECTOR, "a.product-card__link-overlay")
                        product_url = link_element.get_attribute("href")
                        
                        if product_url and product_url not in product_urls_set:
                            product_urls_set.add(product_url)
                    except NoSuchElementException:
                        continue
                
                print(f"Total unique products collected so far: {len(product_urls_set)}")
                
                # Try to find and click "Next" button for pagination
                try:
                    next_button = self.driver.find_element(By.CSS_SELECTOR, "button[aria-label='Next']")
                    
                    if next_button.is_enabled() and next_button.is_displayed():
                        self.driver.execute_script("arguments[0].scrollIntoView(true);", next_button)
                        time.sleep(1)
                        next_button.click()
                        time.sleep(3)
                        page_number += 1
                    else:
                        print("\n✓ Reached last page (Next button disabled)")
                        break
                        
                except NoSuchElementException:
                    print("\n✓ No more pages to scrape")
                    break
                    
            except TimeoutException:
                print(f"⚠ Timeout on page {page_number}, moving on...")
                break
        
        print(f"\n✓ Total unique product URLs collected: {len(product_urls_set)}")
        return list(product_urls_set)
    
    def scroll_page(self):
        """Scroll page to load lazy-loaded images and content"""
        last_height = self.driver.execute_script("return document.body.scrollHeight")
        
        for _ in range(3):  # Scroll 3 times
            self.driver.execute_script("window.scrollTo(0, document.body.scrollHeight);")
            time.sleep(2)
            
            new_height = self.driver.execute_script("return document.body.scrollHeight")
            if new_height == last_height:
                break
            last_height = new_height
    
    def scrape_product_details(self, product_url):
        """Scrape detailed information from individual product page"""
        try:
            self.driver.get(product_url)
            time.sleep(3)
            
            product_data = {
                'Product_URL': product_url,
                'Product_Image_URL': '',
                'Product_Tagging': '',
                'Product_Name': '',
                'Product_Description': '',
                'Original_Price': '',
                'Discount_Price': '',
                'Sizes_Available': '',
                'Vouchers': '',
                'Available_Colors': '',
                'Color_Shown': '',
                'Style_Code': '',
                'Rating_Score': '',
                'Review_Count': ''
            }
            
            # Product Image
            try:
                img_element = self.driver.find_element(By.CSS_SELECTOR, "img[data-testid='product-image']")
                product_data['Product_Image_URL'] = img_element.get_attribute("src")
            except:
                pass
            
            # Product Tagging (e.g., "Just In", "Promo Exclusion", etc.)
            try:
                tagging_element = self.driver.find_element(By.CSS_SELECTOR, "div[data-testid='product-tag']")
                product_data['Product_Tagging'] = tagging_element.text.strip()
            except:
                pass
            
            # Product Name
            try:
                name_element = self.driver.find_element(By.CSS_SELECTOR, "h1[data-testid='product-title']")
                product_data['Product_Name'] = name_element.text.strip()
            except:
                pass
            
            # Product Description
            try:
                desc_element = self.driver.find_element(By.CSS_SELECTOR, "div[data-testid='product-description']")
                product_data['Product_Description'] = desc_element.text.strip()
            except:
                pass
            
            # Prices - Original and Discount
            try:
                # Discount/Current Price
                current_price_element = self.driver.find_element(By.CSS_SELECTOR, "div[data-testid='current-price']")
                product_data['Discount_Price'] = current_price_element.text.strip()
                
                # Original Price (if on sale)
                try:
                    original_price_element = self.driver.find_element(By.CSS_SELECTOR, "div[data-testid='original-price']")
                    product_data['Original_Price'] = original_price_element.text.strip()
                except:
                    # If no original price found, it means no discount
                    product_data['Original_Price'] = product_data['Discount_Price']
            except:
                pass
            
            # Sizes Available
            try:
                size_elements = self.driver.find_elements(By.CSS_SELECTOR, "label[data-testid='size-picker-item']")
                sizes = [size.text.strip() for size in size_elements if size.text.strip()]
                product_data['Sizes_Available'] = ', '.join(sizes)
            except:
                pass
            
            # Vouchers
            try:
                voucher_element = self.driver.find_element(By.CSS_SELECTOR, "div[data-testid='voucher-info']")
                product_data['Vouchers'] = voucher_element.text.strip()
            except:
                pass
            
            # Available Colors
            try:
                color_elements = self.driver.find_elements(By.CSS_SELECTOR, "a[data-testid='color-picker-item']")
                product_data['Available_Colors'] = str(len(color_elements))
            except:
                pass
            
            # Color Shown
            try:
                color_shown_element = self.driver.find_element(By.XPATH, "//div[contains(text(), 'Colour Shown')]/following-sibling::div")
                product_data['Color_Shown'] = color_shown_element.text.strip()
            except:
                pass
            
            # Style Code
            try:
                style_element = self.driver.find_element(By.XPATH, "//div[contains(text(), 'Style')]/following-sibling::div")
                product_data['Style_Code'] = style_element.text.strip()
            except:
                pass
            
            # Rating Score
            try:
                rating_element = self.driver.find_element(By.CSS_SELECTOR, "div[data-testid='star-rating']")
                rating_text = rating_element.get_attribute("aria-label")
                # Extract numeric rating from text like "4.5 Stars"
                rating_match = re.search(r'(\d+\.?\d*)', rating_text)
                if rating_match:
                    product_data['Rating_Score'] = rating_match.group(1)
            except:
                pass
            
            # Review Count
            try:
                review_element = self.driver.find_element(By.CSS_SELECTOR, "span[data-testid='review-count']")
                review_text = review_element.text.strip()
                # Extract number from text like "(1234)"
                review_match = re.search(r'(\d+)', review_text)
                if review_match:
                    product_data['Review_Count'] = review_match.group(1)
            except:
                pass
            
            return product_data
            
        except Exception as e:
            print(f"⚠ Error scraping {product_url}: {str(e)}")
            return None
    
    def scrape_all_products(self):
        """Main scraping workflow"""
        # Step 1 & 2: Open website and scrape all product URLs
        product_urls = self.scrape_product_listing_page()
        
        # Scrape details for each product
        print(f"\n🔍 Starting detailed scraping of {len(product_urls)} products...")
        
        for idx, url in enumerate(product_urls, 1):
            print(f"\n[{idx}/{len(product_urls)}] Scraping: {url}")
            product_data = self.scrape_product_details(url)
            
            if product_data:
                self.all_products.append(product_data)
                
                # Track empty tagging
                if not product_data['Product_Tagging']:
                    self.products_with_empty_tagging += 1
                
                # Track empty discount price
                if not product_data['Discount_Price']:
                    self.products_with_empty_discount += 1
            
            # Be respectful to the server
            time.sleep(2)
        
        print(f"\n✓ Scraping completed! Total products scraped: {len(self.all_products)}")
        
    def filter_and_save_products(self, filename="nike_products.csv"):
        """Step 3 & 4: Filter products and save to CSV"""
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
        """Step 5A: Print top 10 most expensive products"""
        print("\n" + "="*80)
        print("📈 TOP 10 MOST EXPENSIVE PRODUCTS")
        print("="*80)
        
        # Filter products with valid discount price
        products_with_price = [
            p for p in self.all_products 
            if p['Discount_Price']
        ]
        
        # Extract numeric price from string (e.g., "₱ 5,295" -> 5295)
        for product in products_with_price:
            price_text = product['Discount_Price']
            # Remove currency symbols, commas, and extract number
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
        """Step 5B: Create ranking based on rating & review count"""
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
        
        # Assign ranks (same rank for same rating + review count)
        ranked_products = []
        current_rank = 1
        
        for idx, product in enumerate(eligible_products):
            if idx > 0:
                prev_product = eligible_products[idx - 1]
                # Check if rating and review count are the same
                if (product['_rating_score_numeric'] == prev_product['_rating_score_numeric'] and
                    product['_review_count_numeric'] == prev_product['_review_count_numeric']):
                    # Same rank as previous
                    product['Rank'] = ranked_products[-1]['Rank']
                else:
                    # New rank
                    product['Rank'] = current_rank
            else:
                product['Rank'] = current_rank
            
            ranked_products.append(product)
            current_rank += 1
            
            # Stop after top 20
            if len(ranked_products) >= 20:
                break
        
        # Save to CSV
        if ranked_products:
            # Prepare data for CSV (add Rank column at the beginning)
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
    
    def close(self):
        """Close the browser"""
        if self.driver:
            self.driver.quit()
            print("\n✓ Browser closed")


def main():
    """Main execution function"""
    print("="*80)
    print("🏃 NIKE PRODUCT SCRAPER")
    print("="*80)
    
    scraper = NikeScraper()
    
    try:
        # Initialize WebDriver
        scraper.setup_driver()
        
        # Scrape all products
        scraper.scrape_all_products()
        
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
        
    except Exception as e:
        print(f"\n❌ Error occurred: {str(e)}")
        import traceback
        traceback.print_exc()
    
    finally:
        scraper.close()


if __name__ == "__main__":
    main()
