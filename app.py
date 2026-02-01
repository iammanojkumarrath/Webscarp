"""
Nike Products Web Application
Flask app to display scraped Nike product data from Supabase
"""

import os
from flask import Flask, render_template, request, jsonify
from supabase import create_client, Client
from dotenv import load_dotenv
import math

# Load environment variables
load_dotenv()

app = Flask(__name__)

# Supabase configuration
SUPABASE_URL = os.getenv("SUPABASE_URL")
SUPABASE_KEY = os.getenv("SUPABASE_KEY")

if not SUPABASE_URL or not SUPABASE_KEY:
    print("⚠ Warning: SUPABASE_URL and SUPABASE_KEY not set in .env file")
    supabase = None
else:
    supabase: Client = create_client(SUPABASE_URL, SUPABASE_KEY)
    print("✓ Connected to Supabase")


@app.route('/')
def index():
    """Home page - display all products in a table"""
    if not supabase:
        return render_template('error.html', 
                             error="Supabase credentials not configured. Please set up your .env file.")
    
    try:
        # Get pagination parameters
        page = request.args.get('page', 1, type=int)
        per_page = 20
        offset = (page - 1) * per_page
        
        # Get filter parameters
        search_query = request.args.get('search', '').strip()
        tagging_filter = request.args.get('tagging', '').strip()
        
        # Build query
        query = supabase.table('nike_products').select('*', count='exact')
        
        # Apply filters
        if search_query:
            query = query.ilike('product_name', f'%{search_query}%')
        
        if tagging_filter:
            query = query.eq('product_tagging', tagging_filter)
        
        # Get total count and paginated data
        response = query.order('id', desc=True).range(offset, offset + per_page - 1).execute()
        
        products = response.data
        total_products = response.count
        total_pages = math.ceil(total_products / per_page) if total_products else 0
        
        # Get unique tagging values for filter dropdown
        tagging_response = supabase.table('nike_products').select('product_tagging').execute()
        unique_taggings = sorted(list(set([p['product_tagging'] for p in tagging_response.data if p['product_tagging']])))
        
        return render_template('index.html',
                             products=products,
                             page=page,
                             total_pages=total_pages,
                             total_products=total_products,
                             search_query=search_query,
                             tagging_filter=tagging_filter,
                             unique_taggings=unique_taggings)
        
    except Exception as e:
        return render_template('error.html', error=str(e))


@app.route('/product/<int:product_id>')
def product_detail(product_id):
    """Product detail page"""
    if not supabase:
        return render_template('error.html', 
                             error="Supabase credentials not configured.")
    
    try:
        response = supabase.table('nike_products').select('*').eq('id', product_id).execute()
        
        if response.data:
            product = response.data[0]
            return render_template('product_detail.html', product=product)
        else:
            return render_template('error.html', error="Product not found")
        
    except Exception as e:
        return render_template('error.html', error=str(e))


@app.route('/api/products')
def api_products():
    """API endpoint to get products as JSON"""
    if not supabase:
        return jsonify({'error': 'Supabase not configured'}), 500
    
    try:
        page = request.args.get('page', 1, type=int)
        per_page = request.args.get('per_page', 20, type=int)
        offset = (page - 1) * per_page
        
        response = supabase.table('nike_products').select('*', count='exact').range(offset, offset + per_page - 1).execute()
        
        return jsonify({
            'products': response.data,
            'total': response.count,
            'page': page,
            'per_page': per_page
        })
        
    except Exception as e:
        return jsonify({'error': str(e)}), 500


@app.route('/stats')
def stats():
    """Statistics page"""
    if not supabase:
        return render_template('error.html', 
                             error="Supabase credentials not configured.")
    
    try:
        # Get all products for statistics
        response = supabase.table('nike_products').select('*').execute()
        products = response.data
        
        # Calculate statistics
        total_products = len(products)
        
        # Products by tagging
        tagging_counts = {}
        for product in products:
            tag = product.get('product_tagging', 'N/A')
            tagging_counts[tag] = tagging_counts.get(tag, 0) + 1
        
        # Products with reviews
        products_with_reviews = len([p for p in products if p.get('review_count') and p.get('review_count') != ''])
        
        # Average rating
        ratings = [float(p['rating_score']) for p in products if p.get('rating_score') and p.get('rating_score') != '']
        avg_rating = sum(ratings) / len(ratings) if ratings else 0
        
        return render_template('stats.html',
                             total_products=total_products,
                             tagging_counts=tagging_counts,
                             products_with_reviews=products_with_reviews,
                             avg_rating=avg_rating)
        
    except Exception as e:
        return render_template('error.html', error=str(e))


if __name__ == '__main__':
    print("\n" + "="*80)
    print("🌐 NIKE PRODUCTS WEB APPLICATION")
    print("="*80)
    print(f"\n✓ Server starting...")
    print(f"✓ Open your browser to: http://localhost:5000")
    print("\n" + "="*80)
    
    app.run(debug=True, host='0.0.0.0', port=5000)
