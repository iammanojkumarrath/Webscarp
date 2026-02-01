"""
Supabase Data Upload Script
Uploads scraped Nike product data to Supabase database
"""

import os
import pandas as pd
from supabase import create_client, Client
from dotenv import load_dotenv
import json

# Load environment variables
load_dotenv()


class SupabaseUploader:
    """Upload Nike product data to Supabase"""
    
    def __init__(self):
        # Get Supabase credentials from environment variables
        self.supabase_url = os.getenv("SUPABASE_URL")
        self.supabase_key = os.getenv("SUPABASE_KEY")
        
        if not self.supabase_url or not self.supabase_key:
            raise ValueError(
                "Please set SUPABASE_URL and SUPABASE_KEY in your .env file\n"
                "Example:\n"
                "SUPABASE_URL=https://your-project.supabase.co\n"
                "SUPABASE_KEY=your-anon-key"
            )
        
        self.client: Client = create_client(self.supabase_url, self.supabase_key)
        print("✓ Connected to Supabase")
    
    def create_table_sql(self):
        """Generate SQL for creating the products table"""
        sql = """
-- Create Nike Products table
CREATE TABLE IF NOT EXISTS nike_products (
    id BIGSERIAL PRIMARY KEY,
    product_url TEXT UNIQUE NOT NULL,
    product_image_url TEXT,
    product_tagging TEXT,
    product_name TEXT,
    product_description TEXT,
    original_price TEXT,
    discount_price TEXT,
    sizes_available TEXT,
    vouchers TEXT,
    available_colors TEXT,
    color_shown TEXT,
    style_code TEXT,
    rating_score TEXT,
    review_count TEXT,
    created_at TIMESTAMP WITH TIME ZONE DEFAULT NOW()
);

-- Create index on product_url for faster lookups
CREATE INDEX IF NOT EXISTS idx_product_url ON nike_products(product_url);

-- Create index on product_tagging for filtering
CREATE INDEX IF NOT EXISTS idx_product_tagging ON nike_products(product_tagging);
        """
        return sql
    
    def upload_from_csv(self, csv_file="nike_products.csv", batch_size=100):
        """Upload data from CSV to Supabase"""
        print(f"\n📤 Uploading data from {csv_file} to Supabase...")
        
        # Read CSV file
        try:
            df = pd.read_csv(csv_file)
            print(f"✓ Loaded {len(df)} records from CSV")
        except FileNotFoundError:
            print(f"❌ Error: {csv_file} not found!")
            return
        
        # Convert DataFrame to list of dictionaries
        records = df.to_dict('records')
        
        # Convert column names to snake_case for database
        cleaned_records = []
        for record in records:
            cleaned_record = {
                'product_url': str(record.get('Product_URL', '')),
                'product_image_url': str(record.get('Product_Image_URL', '')),
                'product_tagging': str(record.get('Product_Tagging', '')),
                'product_name': str(record.get('Product_Name', '')),
                'product_description': str(record.get('Product_Description', '')),
                'original_price': str(record.get('Original_Price', '')),
                'discount_price': str(record.get('Discount_Price', '')),
                'sizes_available': str(record.get('Sizes_Available', '')),
                'vouchers': str(record.get('Vouchers', '')),
                'available_colors': str(record.get('Available_Colors', '')),
                'color_shown': str(record.get('Color_Shown', '')),
                'style_code': str(record.get('Style_Code', '')),
                'rating_score': str(record.get('Rating_Score', '')),
                'review_count': str(record.get('Review_Count', ''))
            }
            cleaned_records.append(cleaned_record)
        
        # Upload in batches
        total_uploaded = 0
        total_errors = 0
        
        for i in range(0, len(cleaned_records), batch_size):
            batch = cleaned_records[i:i + batch_size]
            
            try:
                # Use upsert to handle duplicates
                response = self.client.table('nike_products').upsert(
                    batch,
                    on_conflict='product_url'
                ).execute()
                
                total_uploaded += len(batch)
                print(f"✓ Uploaded batch {i//batch_size + 1}: {len(batch)} records "
                      f"(Total: {total_uploaded}/{len(cleaned_records)})")
                
            except Exception as e:
                total_errors += len(batch)
                print(f"❌ Error uploading batch {i//batch_size + 1}: {str(e)}")
        
        print(f"\n📊 Upload Summary:")
        print(f"   Total records: {len(cleaned_records)}")
        print(f"   Successfully uploaded: {total_uploaded}")
        print(f"   Errors: {total_errors}")
        
        if total_uploaded > 0:
            print(f"\n✅ Data successfully uploaded to Supabase!")
            print(f"   Table: nike_products")
            print(f"   Database URL: {self.supabase_url}")
    
    def verify_upload(self):
        """Verify data was uploaded correctly"""
        print("\n🔍 Verifying upload...")
        
        try:
            # Get count of records
            response = self.client.table('nike_products').select('id', count='exact').execute()
            count = response.count
            
            print(f"✓ Total records in database: {count}")
            
            # Get sample records
            sample = self.client.table('nike_products').select('*').limit(5).execute()
            
            if sample.data:
                print(f"\n📋 Sample records:")
                for idx, record in enumerate(sample.data, 1):
                    print(f"\n{idx}. {record.get('product_name', 'N/A')}")
                    print(f"   Tagging: {record.get('product_tagging', 'N/A')}")
                    print(f"   Price: {record.get('discount_price', 'N/A')}")
            
        except Exception as e:
            print(f"❌ Error verifying upload: {str(e)}")


def main():
    """Main execution function"""
    print("="*80)
    print("📤 NIKE PRODUCTS - SUPABASE UPLOADER")
    print("="*80)
    
    print("\n📝 Instructions:")
    print("1. Sign up for free account at https://supabase.com/")
    print("2. Create a new project")
    print("3. Go to Project Settings > API")
    print("4. Copy your Project URL and anon/public key")
    print("5. Create a .env file with:")
    print("   SUPABASE_URL=your-project-url")
    print("   SUPABASE_KEY=your-anon-key")
    print("\n" + "="*80)
    
    try:
        # Initialize uploader
        uploader = SupabaseUploader()
        
        # Print SQL for table creation
        print("\n📋 SQL for creating table (run this in Supabase SQL Editor):")
        print("-" * 80)
        print(uploader.create_table_sql())
        print("-" * 80)
        
        # Ask user if table is created
        print("\n⚠ Before uploading, make sure you've created the table in Supabase!")
        response = input("Have you created the table? (yes/no): ").strip().lower()
        
        if response in ['yes', 'y']:
            # Upload data
            uploader.upload_from_csv("nike_products.csv")
            
            # Verify upload
            uploader.verify_upload()
        else:
            print("\n⚠ Please create the table first using the SQL above.")
            print("   Then run this script again.")
        
    except Exception as e:
        print(f"\n❌ Error: {str(e)}")
        import traceback
        traceback.print_exc()


if __name__ == "__main__":
    main()
