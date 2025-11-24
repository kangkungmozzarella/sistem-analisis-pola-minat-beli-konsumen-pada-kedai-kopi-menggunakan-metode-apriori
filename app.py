from flask import Flask, redirect, request, render_template, url_for, session, flash, jsonify
import numpy as np
import pandas as pd
import pymysql
from pymysql.cursors import DictCursor
import pickle
import json
import os
from functools import wraps
from datetime import datetime

# Market Basket Analysis Libraries
from mlxtend.frequent_patterns import apriori, association_rules
from mlxtend.preprocessing import TransactionEncoder

# Plotting libraries
import matplotlib
matplotlib.use('Agg')  # Backend untuk server
import matplotlib.pyplot as plt
import plotly.express as px
import plotly.graph_objects as go
import plotly.utils
from plotly.subplots import make_subplots

# Warnings
import warnings
warnings.filterwarnings('ignore')

app = Flask(__name__)

app.secret_key = "market-basket-analysis-secret-key-2024"

# Fungsi helper untuk koneksi database
def get_db_connection():
    return pymysql.connect(
        host='127.0.0.1',
        user='root',
        password='',
        database='market-basket-analysis',
        charset='utf8mb4',
        cursorclass=DictCursor
    )

# Test database connection function
def test_db_connection():
    try:
        conn = get_db_connection()
        with conn.cursor() as cur:
            cur.execute("SELECT 1")
        conn.close()
        print("Database connection successful")
        return True
    except Exception as e:
        print(f"Database connection failed: {e}")
        return False

# Login required decorator
def login_required(f):
    @wraps(f)
    def decorated_function(*args, **kwargs):
        if 'username' not in session:
            flash('Please log in to access this page')
            return redirect(url_for('login'))
        return f(*args, **kwargs)
    return decorated_function

#-------Login---------#
@app.route('/')
def homepage():
    """Homepage publik"""
    return render_template('index.html')

@app.route('/admin/login', methods=['GET', 'POST'])
def login():
    if request.method == 'POST':
        username = request.form['username'] 
        password = request.form['password']

        try:
            conn = get_db_connection()
            with conn.cursor() as cur:
                cur.execute('SELECT * FROM users WHERE username=%s and password=%s', (username, password))
                user = cur.fetchone()
            conn.close()

            if user:
                session['username'] = user['username']
                session['status'] = "Login"
                flash(f"Welcome, {user['username']}!")
                return redirect(url_for('dashboard'))
            else:
                flash("Username atau Password Salah")
                
        except Exception as e:
            flash("Terjadi kesalahan saat login. Silakan coba lagi.")
            print(f"Database error in login: {str(e)}")

    return render_template('admin/login.html')

@app.route('/logout')
def logout():
    session.clear()
    flash('You have been logged out')
    return redirect(url_for('login'))

#-------Dashboard---------#
@app.route('/dashboard')
@login_required
def dashboard():
    """Dashboard utama untuk Market Basket Analysis"""
    try:
        # Load basic statistics untuk dashboard overview
        with open('flask_data.json', 'r', encoding='utf-8') as f:
            flask_data = json.load(f)
        
        # Extract key metrics untuk dashboard
        basic_stats = flask_data.get('data_overview', {})
        apriori_results = flask_data.get('apriori_results', {})
        association_results = flask_data.get('association_results', {})
        business_insights = flask_data.get('business_insights', {})
        
        dashboard_data = {
            'total_transactions': basic_stats.get('total_transactions', 0),
            'total_customers': basic_stats.get('total_customers', 0),
            'total_products': basic_stats.get('total_products', 0),
            'total_revenue': basic_stats.get('total_revenue', 0),
            'frequent_itemsets': apriori_results.get('total_frequent_itemsets', 0),
            'association_rules': association_results.get('total_rules', 0),
            'strong_rules': association_results.get('rules_quality', {}).get('strong_rules_count', 0),
            'recommendations_count': len(business_insights.get('recommendations', [])),
            'analysis_date': flask_data.get('metadata', {}).get('analysis_date', 'N/A')
        }
        
        return render_template('dashboard/index.html', **dashboard_data)
        
    except Exception as e:
        flash(f'Error loading dashboard data: {str(e)}', 'danger')
        # Return dashboard dengan data kosong jika error
        empty_data = {
            'total_transactions': 0,
            'total_customers': 0,
            'total_products': 0,
            'total_revenue': 0,
            'frequent_itemsets': 0,
            'association_rules': 0,
            'strong_rules': 0,
            'recommendations_count': 0,
            'analysis_date': 'N/A'
        }
        return render_template('dashboard/index.html', **empty_data)

#-------Users CRUD---------#
@app.route('/users')
@login_required
def users():
    conn = get_db_connection()
    with conn.cursor() as cur:
        cur.execute('SELECT * FROM users')
        users = cur.fetchall()
    conn.close()
    return render_template('users/index.html', users=users)

@app.route('/users/add', methods=['POST'])
@login_required
def users_add():
    if request.method == 'POST':
        nama_user = request.form['nama_user']
        username = request.form['username']
        password = request.form['password']

        conn = get_db_connection()
        with conn.cursor() as cur:
            cur.execute('SELECT * FROM users WHERE username = %s', (username,))
            existing_user = cur.fetchone()
            
            if existing_user:
                flash('Username already exists. Please choose another username.', 'danger')
            else:
                cur.execute('INSERT INTO users (nama_user, username, password) VALUES (%s, %s, %s)', 
                          (nama_user, username, password))
                conn.commit()
                flash('User added successfully!', 'success')
        conn.close()
    
    return redirect(url_for('users'))

@app.route('/users/update', methods=['POST'])
@login_required
def users_update():
    if request.method == 'POST':
        user_id = request.form['id']
        nama_user = request.form['nama_user']
        username = request.form['username']
        password = request.form['password']
        
        conn = get_db_connection()
        with conn.cursor() as cur:
            cur.execute('SELECT * FROM users WHERE username = %s AND id_user != %s', (username, user_id))
            existing_user = cur.fetchone()
            
            if existing_user:
                flash('Username already exists. Please choose another username.', 'danger')
            else:
                if password:
                    cur.execute('UPDATE users SET nama_user = %s, username = %s, password = %s WHERE id_user = %s',
                              (nama_user, username, password, user_id))
                else:
                    cur.execute('UPDATE users SET nama_user = %s, username = %s WHERE id_user = %s',
                              (nama_user, username, user_id))
                
                conn.commit()
                flash('User updated successfully!', 'success')
        conn.close()
    
    return redirect(url_for('users'))

@app.route('/users/delete', methods=['POST'])
@login_required
def users_delete():
    if request.method == 'POST':
        user_id = request.form['id']
        
        conn = get_db_connection()
        with conn.cursor() as cur:
            cur.execute('SELECT username FROM users WHERE id_user = %s', (user_id,))
            user = cur.fetchone()
            
            if user and user['username'] == session['username']:
                flash('You cannot delete your own account while logged in.', 'danger')
            else:
                cur.execute('DELETE FROM users WHERE id_user = %s', (user_id,))
                conn.commit()
                flash('User deleted successfully!', 'success')
        conn.close()
    
    return redirect(url_for('users'))

#-------Menu CRUD Routes---------#
@app.route('/menu')
@login_required
def menu():
    """Halaman manajemen menu café"""
    try:
        conn = get_db_connection()
        with conn.cursor() as cur:
            # Get all menu items
            cur.execute('SELECT * FROM menu ORDER BY kategori, nama_produk')
            menus = cur.fetchall()
            
            # Get statistics by category
            cur.execute('''
                SELECT 
                    SUM(CASE WHEN kategori = "COFFEE" THEN 1 ELSE 0 END) as coffee,
                    SUM(CASE WHEN kategori = "HITAM_PUTIH_NEW_ERA" THEN 1 ELSE 0 END) as specialty,
                    SUM(CASE WHEN kategori = "NON_COFFEE" THEN 1 ELSE 0 END) as non_coffee,
                    SUM(CASE WHEN kategori = "FOOD_SNACK" THEN 1 ELSE 0 END) as food,
                    SUM(CASE WHEN kategori = "JUICE" THEN 1 ELSE 0 END) as juice,
                    COUNT(*) as total
                FROM menu WHERE status = 'aktif'
            ''')
            stats = cur.fetchone()
            
        conn.close()
        
        return render_template('menu/index.html', 
                             title='Menu Management',
                             menus=menus, 
                             stats=stats)
                             
    except Exception as e:
        flash(f'Error loading menu: {str(e)}', 'danger')
        return render_template('menu/index.html', 
                             title='Menu Management',
                             menus=[], 
                             stats={'coffee': 0, 'specialty': 0, 'non_coffee': 0, 'food': 0, 'juice': 0, 'total': 0})

@app.route('/menu/add', methods=['POST'])
@login_required
def menu_add():
    """Tambah menu baru"""
    if request.method == 'POST':
        kategori = request.form['kategori']
        nama_produk = request.form['nama_produk']
        harga = request.form['harga']
        status = request.form.get('status', 'aktif')
        deskripsi = request.form.get('deskripsi', '')

        try:
            conn = get_db_connection()
            with conn.cursor() as cur:
                # Check if product already exists
                cur.execute('SELECT * FROM menu WHERE nama_produk = %s AND kategori = %s', 
                          (nama_produk, kategori))
                existing_menu = cur.fetchone()
                
                if existing_menu:
                    flash('Menu dengan nama dan kategori yang sama sudah ada!', 'danger')
                else:
                    cur.execute('''
                        INSERT INTO menu (kategori, nama_produk, harga, status, deskripsi) 
                        VALUES (%s, %s, %s, %s, %s)
                    ''', (kategori, nama_produk, int(harga), status, deskripsi))
                    conn.commit()
                    flash('Menu berhasil ditambahkan!', 'success')
            conn.close()
            
        except Exception as e:
            flash(f'Error menambah menu: {str(e)}', 'danger')
    
    return redirect(url_for('menu'))

@app.route('/menu/update', methods=['POST'])
@login_required
def menu_update():
    """Update menu"""
    if request.method == 'POST':
        menu_id = request.form['id_menu']
        kategori = request.form['kategori']
        nama_produk = request.form['nama_produk']
        harga = request.form['harga']
        status = request.form.get('status', 'aktif')
        deskripsi = request.form.get('deskripsi', '')
        
        try:
            conn = get_db_connection()
            with conn.cursor() as cur:
                # Check if another menu with same name and category exists
                cur.execute('''
                    SELECT * FROM menu 
                    WHERE nama_produk = %s AND kategori = %s AND id_menu != %s
                ''', (nama_produk, kategori, menu_id))
                existing_menu = cur.fetchone()
                
                if existing_menu:
                    flash('Menu dengan nama dan kategori yang sama sudah ada!', 'danger')
                else:
                    cur.execute('''
                        UPDATE menu 
                        SET kategori = %s, nama_produk = %s, harga = %s, status = %s, deskripsi = %s
                        WHERE id_menu = %s
                    ''', (kategori, nama_produk, int(harga), status, deskripsi, menu_id))
                    conn.commit()
                    flash('Menu berhasil diupdate!', 'success')
            conn.close()
            
        except Exception as e:
            flash(f'Error mengupdate menu: {str(e)}', 'danger')
    
    return redirect(url_for('menu'))

@app.route('/menu/delete', methods=['POST'])
@login_required
def menu_delete():
    """Delete menu"""
    if request.method == 'POST':
        menu_id = request.form['id_menu']
        
        try:
            conn = get_db_connection()
            with conn.cursor() as cur:
                # Get menu name for confirmation message
                cur.execute('SELECT nama_produk FROM menu WHERE id_menu = %s', (menu_id,))
                menu = cur.fetchone()
                
                if menu:
                    cur.execute('DELETE FROM menu WHERE id_menu = %s', (menu_id,))
                    conn.commit()
                    flash(f'Menu "{menu["nama_produk"]}" berhasil dihapus!', 'success')
                else:
                    flash('Menu tidak ditemukan!', 'danger')
            conn.close()
            
        except Exception as e:
            flash(f'Error menghapus menu: {str(e)}', 'danger')
    
    return redirect(url_for('menu'))

@app.route('/menu/upload', methods=['POST'])
@login_required
def menu_upload():
    """Upload menu CSV"""
    if 'file' not in request.files:
        flash('No file selected', 'danger')
        return redirect(url_for('menu'))
    
    file = request.files['file']
    if file.filename == '':
        flash('No file selected', 'danger')
        return redirect(url_for('menu'))
    
    if file and file.filename.endswith('.csv'):
        try:
            # Read CSV
            df = pd.read_csv(file)
            
            # Validate columns
            required_columns = ['Kategori', 'Nama_Produk', 'Harga']
            if not all(col in df.columns for col in required_columns):
                flash(f'CSV must contain columns: {", ".join(required_columns)}', 'danger')
                return redirect(url_for('menu'))
            
            # Clean data
            df = df.dropna(subset=['Kategori', 'Nama_Produk', 'Harga'])
            
            # Insert to database
            conn = get_db_connection()
            success_count = 0
            duplicate_count = 0
            
            with conn.cursor() as cur:
                for _, row in df.iterrows():
                    try:
                        # Check if menu already exists
                        cur.execute('''
                            SELECT * FROM menu 
                            WHERE nama_produk = %s AND kategori = %s
                        ''', (row['Nama_Produk'], row['Kategori']))
                        
                        if cur.fetchone():
                            duplicate_count += 1
                            continue
                        
                        # Insert new menu
                        cur.execute('''
                            INSERT INTO menu (kategori, nama_produk, harga, status) 
                            VALUES (%s, %s, %s, %s)
                        ''', (
                            row['Kategori'],
                            row['Nama_Produk'], 
                            int(row['Harga']),
                            'aktif'
                        ))
                        success_count += 1
                        
                    except Exception as e:
                        print(f"Error inserting row: {e}")
                        continue
                
                conn.commit()
            conn.close()
            
            flash(f'Successfully uploaded {success_count} menu items. {duplicate_count} duplicates skipped.', 'success')
            
        except Exception as e:
            flash(f'Error processing CSV: {str(e)}', 'danger')
    else:
        flash('Please upload a valid CSV file', 'danger')
    
    return redirect(url_for('menu'))

#-------Dataset Transaksi Routes---------#
@app.route('/dataset')
@login_required
def dataset():
    """Halaman dataset transaksi café"""
    try:
        conn = get_db_connection()
        with conn.cursor() as cur:
            # Get all transaction data
            cur.execute('SELECT * FROM dataset_transaksi ORDER BY tanggal DESC, id_transaksi')
            datasets = cur.fetchall()
            
            # Get statistics from view
            cur.execute('SELECT * FROM v_transaction_summary')
            stats = cur.fetchone()
            
            # If no stats (empty table), provide defaults
            if not stats:
                stats = {
                    'total_transactions': 0,
                    'unique_customers': 0,
                    'unique_products': 0,
                    'total_quantity': 0,
                    'total_revenue': 0,
                    'total_records': 0
                }
            
        conn.close()
        
        return render_template('dataset/index.html', 
                             title='Dataset Transaksi',
                             datasets=datasets, 
                             stats=stats)
                             
    except Exception as e:
        flash(f'Error loading dataset: {str(e)}', 'danger')
        return render_template('dataset/index.html', 
                             title='Dataset Transaksi',
                             datasets=[], 
                             stats={
                                 'total_transactions': 0,
                                 'unique_customers': 0,
                                 'unique_products': 0,
                                 'total_quantity': 0,
                                 'total_revenue': 0,
                                 'total_records': 0
                             })

@app.route('/dataset/upload', methods=['POST'])
@login_required
def dataset_upload():
    """Upload dataset transaksi CSV"""
    if 'file' not in request.files:
        flash('No file selected', 'danger')
        return redirect(url_for('dataset'))
    
    file = request.files['file']
    if file.filename == '':
        flash('No file selected', 'danger')
        return redirect(url_for('dataset'))
    
    if file and file.filename.endswith('.csv'):
        try:
            # Read CSV
            df = pd.read_csv(file)
            
            # Validate columns
            required_columns = ['Tanggal', 'ID_Transaksi', 'ID_Customer', 'Produk', 'Quantity', 'Harga_Satuan', 'Total_Per_Item']
            if not all(col in df.columns for col in required_columns):
                flash(f'CSV must contain columns: {", ".join(required_columns)}', 'danger')
                return redirect(url_for('dataset'))
            
            # Clean data
            df = df.dropna(subset=required_columns)
            
            # Validate data types
            try:
                df['Quantity'] = pd.to_numeric(df['Quantity'], errors='coerce')
                df['Harga_Satuan'] = pd.to_numeric(df['Harga_Satuan'], errors='coerce')
                df['Total_Per_Item'] = pd.to_numeric(df['Total_Per_Item'], errors='coerce')
                df['Tanggal'] = pd.to_datetime(df['Tanggal'], errors='coerce')
                
                # Remove rows with invalid data
                df = df.dropna()
                
            except Exception as e:
                flash(f'Error validating data types: {str(e)}', 'danger')
                return redirect(url_for('dataset'))
            
            # Clear existing data and insert new data
            conn = get_db_connection()
            success_count = 0
            
            with conn.cursor() as cur:
                # Clear existing data
                cur.execute('DELETE FROM dataset_transaksi')
                
                # Insert new data
                for _, row in df.iterrows():
                    try:
                        cur.execute('''
                            INSERT INTO dataset_transaksi 
                            (tanggal, id_transaksi, id_customer, produk, quantity, harga_satuan, total_per_item) 
                            VALUES (%s, %s, %s, %s, %s, %s, %s)
                        ''', (
                            row['Tanggal'].strftime('%Y-%m-%d'),
                            str(row['ID_Transaksi']),
                            str(row['ID_Customer']),
                            str(row['Produk']),
                            int(row['Quantity']),
                            int(row['Harga_Satuan']),
                            int(row['Total_Per_Item'])
                        ))
                        success_count += 1
                        
                    except Exception as e:
                        print(f"Error inserting row: {e}")
                        continue
                
                conn.commit()
            conn.close()
            
            flash(f'Successfully uploaded {success_count} transaction records', 'success')
            
        except Exception as e:
            flash(f'Error processing CSV: {str(e)}', 'danger')
    else:
        flash('Please upload a valid CSV file', 'danger')
    
    return redirect(url_for('dataset'))

@app.route('/api/dataset-stats')
@login_required
def get_dataset_stats():
    """API endpoint untuk mendapatkan statistik dataset"""
    try:
        conn = get_db_connection()
        with conn.cursor() as cur:
            # Get basic stats
            cur.execute('SELECT * FROM v_transaction_summary')
            basic_stats = cur.fetchone()
            
            # Get monthly trend
            cur.execute('SELECT * FROM v_monthly_summary ORDER BY month_year DESC LIMIT 6')
            monthly_trend = cur.fetchall()
            
            # Get top products
            cur.execute('SELECT * FROM v_product_summary ORDER BY total_revenue DESC LIMIT 10')
            top_products = cur.fetchall()
            
            # Get top customers
            cur.execute('SELECT * FROM v_customer_summary ORDER BY total_spending DESC LIMIT 10')
            top_customers = cur.fetchall()
            
        conn.close()
        
        return jsonify({
            'status': 'success',
            'data': {
                'basic_stats': basic_stats,
                'monthly_trend': monthly_trend,
                'top_products': top_products,
                'top_customers': top_customers
            },
            'timestamp': datetime.now().isoformat()
        })
        
    except Exception as e:
        return jsonify({
            'status': 'error',
            'message': str(e),
            'timestamp': datetime.now().isoformat()
        }), 500
        
       

#-------Tentang---------#
@app.route('/tentang')
@login_required
def tentang():
    """Halaman informasi tentang penelitian Market Basket Analysis"""
    return render_template('tentang/index.html')

#-------Market Basket Analysis Results Routes---------#
@app.route('/hasil-analisis')
@login_required
def hasil_analisis():
    """Halaman utama hasil analisis Market Basket"""
    try:
        # Load data from files
        flask_data = load_analysis_data()
        viz_data = load_visualization_data()
        
        # Check if analysis data is available
        data_available = bool(flask_data and len(flask_data) > 0)
        
        # Prepare template data dengan struktur yang aman
        template_data = {
            'title': 'Hasil Analisis Market Basket',
            'data_available': data_available,
            'dataset_info': flask_data.get('dataset_info', {}),
            'cleaning_stats': flask_data.get('cleaning_stats', {}),
            'apriori_results': flask_data.get('apriori_results', {}),
            'association_results': flask_data.get('association_results', {}),
            'business_insights': flask_data.get('business_insights', {}),
            'basket_preparation': flask_data.get('basket_preparation', {}),
            'evaluation_metrics': flask_data.get('evaluation_metrics', {}),
            'visualization_data': viz_data
        }
        
        return render_template('hasil-analisis/index.html', **template_data)
        
    except Exception as e:
        flash(f'Error loading analysis data: {str(e)}', 'danger')
        # Return template dengan data kosong jika error
        return render_template('hasil-analisis/index.html',
                             title='Hasil Analisis Market Basket',
                             data_available=False,
                             dataset_info={},
                             cleaning_stats={},
                             apriori_results={},
                             association_results={},
                             business_insights={},
                             basket_preparation={},
                             evaluation_metrics={},
                             visualization_data={})

#-------Helper Functions untuk Data Loading---------#
def load_analysis_data():
    """Helper function untuk load semua data analysis dari file JSON"""
    try:
        # Coba file dari Jupyter Notebook dulu
        if os.path.exists('flask_components/flask_data_package.json'):
            with open('flask_components/flask_data_package.json', 'r', encoding='utf-8') as f:
                return json.load(f)
        # Fallback ke file lama
        elif os.path.exists('flask_data.json'):
            with open('flask_data.json', 'r', encoding='utf-8') as f:
                return json.load(f)
        else:
            return {}
    except Exception as e:
        print(f"Error loading analysis data: {e}")
        return {}

def load_visualization_data():
    """Helper function untuk load data visualisasi dari file JSON"""
    try:
        # Coba file dari Jupyter Notebook dulu
        if os.path.exists('flask_components/visualizations/visualization_data.json'):
            with open('flask_components/visualizations/visualization_data.json', 'r', encoding='utf-8') as f:
                return json.load(f)
        # Fallback ke file lama
        elif os.path.exists('flask_visualizations.json'):
            with open('flask_visualizations.json', 'r', encoding='utf-8') as f:
                return json.load(f)
        else:
            return {}
    except Exception as e:
        print(f"Error loading visualization data: {e}")
        return {}

def load_dataframes():
    """Helper function untuk load dataframes dari file pickle"""
    try:
        with open('flask_dataframes.pkl', 'rb') as f:
            return pickle.load(f)
    except FileNotFoundError:
        print("flask_dataframes.pkl not found")
        return {}
    except Exception as e:
        print(f"Error loading dataframes: {e}")
        return {}

#-------API Endpoints untuk Data---------#
@app.route('/api/analysis-summary')
@login_required
def get_analysis_summary():
    """API endpoint untuk mendapatkan ringkasan analisis"""
    try:
        flask_data = load_analysis_data()
        
        summary = {
            'dataset_overview': flask_data.get('data_overview', {}),
            'analysis_metadata': flask_data.get('metadata', {}),
            'key_metrics': {
                'apriori_itemsets': flask_data.get('apriori_results', {}).get('total_frequent_itemsets', 0),
                'association_rules': flask_data.get('association_results', {}).get('total_rules', 0),
                'recommendations': len(flask_data.get('business_insights', {}).get('recommendations', []))
            }
        }
        
        return jsonify({
            'status': 'success',
            'data': summary,
            'timestamp': datetime.now().isoformat()
        })
        
    except Exception as e:
        return jsonify({
            'status': 'error',
            'message': str(e),
            'timestamp': datetime.now().isoformat()
        }), 500

@app.route('/api/visualization-data/<chart_type>')
@login_required
def get_visualization_data(chart_type):
    """API endpoint untuk mendapatkan data visualisasi spesifik"""
    try:
        viz_data = load_visualization_data()
        
        if chart_type in viz_data:
            return jsonify({
                'status': 'success',
                'data': viz_data[chart_type],
                'timestamp': datetime.now().isoformat()
            })
        else:
            return jsonify({
                'status': 'error',
                'message': f'Chart type {chart_type} not found',
                'available_types': list(viz_data.keys())
            }), 404
            
    except Exception as e:
        return jsonify({
            'status': 'error',
            'message': str(e),
            'timestamp': datetime.now().isoformat()
        }), 500

#-------Status Check Routes---------#
@app.route('/analysis-status')
@login_required
def analysis_status():
    """Check status ketersediaan file analisis"""
    required_files = [
        'flask_data.json',
        'flask_dataframes.pkl',
        'flask_visualizations.json',
        'flask_config.json'
    ]
    
    missing_files = []
    for file_path in required_files:
        if not os.path.exists(file_path):
            missing_files.append(file_path)
    
    if len(missing_files) == 0:
        return jsonify({
            'status': 'ready',
            'message': 'All analysis files are available',
            'files_count': len(required_files)
        })
    else:
        return jsonify({
            'status': 'incomplete',
            'message': f'Missing {len(missing_files)} analysis files',
            'missing_files': missing_files
        }), 404

if __name__ == '__main__':
    # Test database connection on startup
    print("Testing database connection...")
    if test_db_connection():
        print("Starting Flask application for Market Basket Analysis...")
        app.run(debug=True)
    else:
        print("Failed to start: Database connection error")