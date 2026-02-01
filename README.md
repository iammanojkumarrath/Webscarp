# 🏃 Nike Products Web Scraper

A comprehensive web scraping project that extracts Nike product data from Nike Philippines website, performs analysis, stores data in Supabase, and displays it through a web application.

## 📋 Features

### Core Features
- ✅ **Web Scraping**: Automated scraping of Nike Philippines website with pagination support
- ✅ **Data Extraction**: Extracts 14 fields per product (URL, Image, Name, Price, Rating, etc.)
- ✅ **Data Filtering**: Filters products by tagging and discount price
- ✅ **Analytics**: Top 10 most expensive products and Top 20 by rating/reviews
- ✅ **CSV Export**: Exports filtered data to CSV files

### Bonus Features (Optional)
- 🎁 **Supabase Integration**: Upload scraped data to cloud database
- 🎁 **Web Application**: Flask-based web app with search, filters, and pagination
- 🎁 **API Endpoint**: RESTful API to access product data
- 🎁 **Statistics Dashboard**: Visual statistics and charts

## 🚀 Quick Start

### Prerequisites
- Python 3.8 or higher
- Google Chrome browser
- Internet connection

### Installation

1. **Clone or download this project**
```powershell
cd C:\project
```

2. **Install dependencies**
```powershell
pip install -r requirements.txt
```

3. **Run the scraper**
```powershell
python nike_scraper.py
```

The script will:
- Open Nike Philippines website
- Scrape all product pages with pagination
- Extract product details
- Filter by tagging and discount price
- Generate CSV files
- Display analytics in console

## 📁 Project Structure

```
C:\project\
├── nike_scraper.py          # Main scraper script
├── supabase_upload.py       # Supabase data upload (bonus)
├── app.py                   # Flask web application (bonus)
├── requirements.txt         # Python dependencies
├── .env.example            # Environment variables template
├── README.md               # This file
├── templates/              # HTML templates for web app
│   ├── base.html
│   ├── index.html
│   ├── product_detail.html
│   ├── stats.html
│   └── error.html
└── static/                 # Static files (if needed)
```

## 📊 Output Files

After running the scraper, you'll get:

1. **nike_products.csv** - Main product data (only products with valid tagging and discount price)
2. **top_20_rating_review.csv** - Top 20 products ranked by rating and review count
3. **Console Output** - Statistics and Top 10 most expensive products

## 📝 Data Fields

Each product record contains:
- Product_URL
- Product_Image_URL
- Product_Tagging
- Product_Name
- Product_Description
- Original_Price
- Discount_Price
- Sizes_Available
- Vouchers
- Available_Colors
- Color_Shown
- Style_Code
- Rating_Score
- Review_Count

## 🔍 Data Filtering Rules

### Step 3: Tagging Filter
- Products with empty `Product_Tagging` are counted but **NOT** included in the main CSV
- Console displays: `Total products with empty tagging: X`

### Step 4: CSV Export
- Only products with **non-empty** `Product_Tagging` AND **non-empty** `Discount_Price` are saved
- All other fields are stored as-is

## 📈 Analytics Features

### A. Top 10 Most Expensive Products
- Sorted by `Discount_Price` (descending)
- Displays: Product Name, Price, URL
- Printed to console (no CSV file)

### B. Top 20 Rating & Review Ranking
- **Eligibility**: Review Count > 150
- **Ranking Rules**:
  1. Higher Rating Score = higher rank
  2. Same rating → Compare Review Count
  3. Same rating + review count → Assign same rank
- **Output**: `top_20_rating_review.csv`

## 🎁 Bonus: Supabase Integration

### Setup Supabase

1. **Create Supabase account**
   - Go to https://supabase.com/
   - Sign up for free account

2. **Create new project**
   - Click "New Project"
   - Choose organization and region
   - Wait for project to be ready

3. **Get credentials**
   - Go to Project Settings > API
   - Copy `Project URL` and `anon/public key`

4. **Configure environment**
```powershell
# Copy template
copy .env.example .env

# Edit .env file with your credentials
notepad .env
```

5. **Create database table**
```powershell
python supabase_upload.py
```
This will display SQL to create the table. Copy and run it in Supabase SQL Editor.

6. **Upload data**
Run the script again and confirm table is created to upload data.

## 🌐 Bonus: Web Application

### Running the Web App

1. **Make sure Supabase is configured** (see above)

2. **Run Flask app**
```powershell
python app.py
```

3. **Open browser**
   - Navigate to: http://localhost:5000
   - Browse products with search and filters
   - View detailed product pages
   - Check statistics dashboard

### Web App Features
- **Home Page**: Paginated product list with search and filters
- **Product Detail**: Full product information
- **Statistics**: Visual analytics and charts
- **API Endpoint**: JSON API at `/api/products`

### Deployment Options
The web app can be deployed to:
- **Render** (https://render.com/) - Free tier available
- **Railway** (https://railway.app/) - Free tier available
- **Replit** (https://replit.com/) - Free tier available
- **PythonAnywhere** (https://www.pythonanywhere.com/) - Free tier available

## 🛠️ Technical Details

### Scraping Technology
- **Selenium WebDriver**: For dynamic page interaction
- **Chrome WebDriver**: Automated Chrome browser
- **Pandas**: Data manipulation and CSV export
- **BeautifulSoup**: HTML parsing (if needed)

### Web Application Stack
- **Flask**: Python web framework
- **Supabase**: PostgreSQL database
- **Jinja2**: HTML templating

### Key Features
- **Pagination handling**: Automatically clicks through all pages
- **Duplicate prevention**: Uses set to avoid duplicate URLs
- **Rate limiting**: 2-second delay between requests
- **Error handling**: Try-catch blocks for robustness
- **Lazy loading**: Scrolls page to load images

## ⚙️ Configuration

### Scraper Settings
Edit `nike_scraper.py` to customize:
- `base_url`: Target website URL
- Delay times: Adjust `time.sleep()` values
- Headless mode: Uncomment `chrome_options.add_argument('--headless')`

### Web App Settings
Edit `app.py` to customize:
- Port: Change `port=5000` in `app.run()`
- Items per page: Change `per_page = 20`

## 🐛 Troubleshooting

### Chrome WebDriver Issues
```powershell
# Manually install ChromeDriver
# Download from: https://chromedriver.chromium.org/
# Place in PATH or project directory
```

### Module Not Found
```powershell
pip install -r requirements.txt --upgrade
```

### Selenium Timeout
- Check internet connection
- Nike website might be slow or blocking
- Increase timeout values in script

### Supabase Connection Error
- Verify credentials in `.env` file
- Check Supabase project is active
- Ensure table is created

## 📚 Usage Examples

### Basic Scraping
```powershell
python nike_scraper.py
```

### Upload to Supabase
```powershell
python supabase_upload.py
```

### Run Web App
```powershell
python app.py
```

### Custom Scraping (modify script)
```python
scraper = NikeScraper("https://www.nike.com/ph/w/sale")
scraper.setup_driver()
scraper.scrape_all_products()
```

## 📊 Console Output Example

```
================================================================================
🏃 NIKE PRODUCT SCRAPER
================================================================================
✓ Chrome WebDriver initialized successfully

🌐 Opening Nike Philippines website: https://www.nike.com/ph/w

📄 Scraping page 1...
Found 60 products on page 1
Total unique products collected so far: 60

...

✓ Total unique product URLs collected: 240

📊 Filtering products...
Total products with empty tagging: 15
Products excluded (empty tagging or empty discount price): 45
Products to be saved: 195

✓ Data saved to nike_products.csv

================================================================================
📈 TOP 10 MOST EXPENSIVE PRODUCTS
================================================================================

1. Air Jordan 1 High
   Price: ₱ 12,295
   URL: https://www.nike.com/...

...

================================================================================
⭐ TOP 20 PRODUCTS BY RATING & REVIEW COUNT
================================================================================
Products with Review Count > 150: 45

✓ Top 20 ranking saved to top_20_rating_review.csv

================================================================================
✅ ALL TASKS COMPLETED SUCCESSFULLY!
================================================================================

📦 Deliverables created:
   1. nike_products.csv - Main product data
   2. top_20_rating_review.csv - Top 20 ranked products
   3. Console output with statistics
```

## ⚠️ Important Notes

1. **Respect Website Terms**: 
   - Be mindful of Nike's terms of service
   - Don't send excessive requests
   - Use appropriate delays between requests

2. **Website Changes**: 
   - Website structure may change
   - CSS selectors might need updates
   - Monitor for errors

3. **Data Privacy**: 
   - Don't share Supabase credentials
   - Keep `.env` file private
   - Don't commit credentials to git

4. **Rate Limiting**: 
   - Script includes 2-second delays
   - Adjust if needed for your use case

## 📧 Support

If you encounter issues:
1. Check console output for error messages
2. Verify all dependencies are installed
3. Ensure Chrome browser is up to date
4. Check internet connection
5. Review troubleshooting section above

## 📜 License

This project is for educational purposes only. Ensure you comply with Nike's terms of service and robots.txt when scraping.

## 🎯 Submission Checklist

- [x] nike_scraper.py - Main scraper script
- [x] nike_products.csv - Filtered product data
- [x] top_20_rating_review.csv - Top 20 ranking
- [x] Console output with statistics
- [x] supabase_upload.py - Bonus: Database upload
- [x] app.py - Bonus: Web application
- [x] README.md - Complete documentation

---

**Built with ❤️ for Nike Product Scraping Challenge**
