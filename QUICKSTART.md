# ⚡ Quick Start Guide

Get the Nike scraper running in 5 minutes!

## 🎯 Goal
Scrape Nike Philippines website and generate CSV files with product data and analytics.

## 📋 Prerequisites Check

Before starting, make sure you have:
- ✅ Python 3.8+ installed (`python --version`)
- ✅ Google Chrome browser installed
- ✅ Internet connection

## 🚀 Step-by-Step Setup

### Step 1: Install Dependencies (2 minutes)

Open PowerShell in the project directory and run:

```powershell
pip install -r requirements.txt
```

**What this does**: Installs all required Python packages (Selenium, Pandas, etc.)

**Expected output**: Package installation messages, no errors

### Step 2: Run the Scraper (Time varies)

```powershell
python nike_scraper.py
```

**What this does**:
1. Opens Chrome browser automatically
2. Navigates to Nike Philippines website
3. Scrapes all products with pagination
4. Extracts 14 fields per product
5. Filters by tagging and discount price
6. Generates CSV files
7. Displays analytics

**Expected time**: 10-30 minutes depending on number of products

**Watch for**:
- Chrome browser opening automatically
- Console showing progress messages
- Products being scraped one by one

### Step 3: Check Output Files

After completion, you should see:

```
✅ nike_products.csv          - Main filtered product data
✅ top_20_rating_review.csv   - Top 20 ranked products
✅ Console output             - Statistics and Top 10 expensive
```

**Verify files exist**:
```powershell
dir *.csv
```

## 📊 Understanding the Output

### nike_products.csv
- Contains ALL products with valid tagging AND discount price
- 14 columns as specified in requirements
- Ready for analysis or submission

### top_20_rating_review.csv  
- Top 20 products with Review Count > 150
- Ranked by rating score, then review count
- Includes 'Rank' column

### Console Output
Look for these sections:
1. **Empty tagging count**: `Total products with empty tagging: X`
2. **Top 10 expensive products**: Name, Price, URL
3. **Top 20 ranking**: Products with ratings and reviews

## 🎁 Bonus: Supabase & Web App (Optional)

Want to go further? Follow these additional steps:

### Bonus Part 1: Upload to Supabase (10 minutes)

1. **Create Supabase account**:
   - Go to https://supabase.com/
   - Sign up (free)
   - Create new project

2. **Get credentials**:
   - Project Settings → API
   - Copy URL and anon key

3. **Configure locally**:
```powershell
copy .env.example .env
notepad .env
```

Add your credentials:
```
SUPABASE_URL=https://your-project.supabase.co
SUPABASE_KEY=your-anon-key
```

4. **Run upload script**:
```powershell
python supabase_upload.py
```

Follow the prompts to create table and upload data.

### Bonus Part 2: Run Web App (5 minutes)

After Supabase is set up:

```powershell
python app.py
```

Open browser to: http://localhost:5000

**Features**:
- Browse all products
- Search and filter
- View product details
- See statistics
- API endpoint

## 🐛 Common Issues & Solutions

### Issue: "ChromeDriver not found"
**Solution**: 
```powershell
pip install webdriver-manager --upgrade
```
Script will auto-download ChromeDriver

### Issue: "Module not found"
**Solution**:
```powershell
pip install -r requirements.txt --force-reinstall
```

### Issue: "Chrome version mismatch"
**Solution**: Update Chrome browser to latest version

### Issue: Scraper takes too long
**Solution**: This is normal! Nike has many products. Be patient.

### Issue: Some products missing data
**Solution**: This is expected. Not all products have all fields filled.

## ⚙️ Configuration Options

### Speed up scraping (use with caution)
Edit `nike_scraper.py`, line 275:
```python
time.sleep(1)  # Change from 2 to 1 second
```

### Run headless (no browser window)
Edit `nike_scraper.py`, line 36:
```python
chrome_options.add_argument('--headless')  # Uncomment this line
```

### Change target URL
Edit `nike_scraper.py`, line 23:
```python
self.base_url = "https://www.nike.com/ph/w/sale"  # Example: sale items only
```

## 📁 File Locations

All output files are saved in the current directory:
```
C:\project\
├── nike_products.csv           ← Main output
├── top_20_rating_review.csv    ← Analytics output
└── nike_scraper.py             ← Source code
```

## 🎯 Submission Checklist

Before submitting, verify you have:

- [ ] `nike_scraper.py` - Source code
- [ ] `nike_products.csv` - Main filtered data
- [ ] `top_20_rating_review.csv` - Top 20 ranking
- [ ] Screenshot/text of console output
- [ ] (Bonus) Supabase setup complete
- [ ] (Bonus) Web app running

## 🆘 Need Help?

### Check these first:
1. **Console output**: Read error messages carefully
2. **README.md**: Full documentation available
3. **Python version**: Must be 3.8 or higher
4. **Chrome installed**: Required for Selenium

### Debug mode:
```powershell
# Run with verbose output
python -v nike_scraper.py
```

## 🎓 What You're Building

This project demonstrates:
- ✅ Web scraping with Selenium
- ✅ Data extraction and cleaning
- ✅ CSV file generation
- ✅ Data analytics and ranking
- ✅ Database integration (bonus)
- ✅ Full-stack web app (bonus)

## ⏱️ Time Estimates

| Task | Time | Required |
|------|------|----------|
| Install dependencies | 2 min | ✅ Yes |
| Run scraper | 10-30 min | ✅ Yes |
| Setup Supabase | 10 min | 🎁 Bonus |
| Run web app | 5 min | 🎁 Bonus |
| Deploy app | 15 min | 🎁 Bonus |
| **Total (required)** | **12-32 min** | - |
| **Total (with bonus)** | **42-62 min** | - |

*Note: Scraping time varies based on number of products*

## 🚦 Success Indicators

You know it's working when:
1. ✅ Chrome opens automatically
2. ✅ Console shows "Scraping page X..."
3. ✅ Progress updates appear
4. ✅ CSV files are created
5. ✅ Console shows "ALL TASKS COMPLETED"

## 💡 Pro Tips

1. **Don't close browser**: Let it run automatically
2. **Check internet**: Stable connection needed
3. **Be patient**: Scraping takes time
4. **Read console**: Progress updates are helpful
5. **Test small**: Start with 1-2 pages to test

## 🎉 You're Ready!

Run this command to start:
```powershell
python nike_scraper.py
```

And watch the magic happen! 🚀

---

**Questions?** Check README.md for detailed documentation.

**Issues?** Review the Troubleshooting section above.

**Ready to submit?** Make sure you have all deliverables!
