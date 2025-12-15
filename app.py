from flask import Flask, render_template, request, redirect, url_for, session, flash
import os

app = Flask(__name__)
app.secret_key = "replace_this_with_a_random_secret_in_production"

# Demo users (do NOT use plaintext passwords in production)
USERS = {
    "user1": "password123",
    "admin": "adminpass"
}

# Updated product catalog: 8 products (image filenames expected in static/images/)
PRODUCTS = [
    {"id": 1, "title": "Wireless Headphones", "price": 1499.00, "desc": "High-quality wireless headphones with long battery life.", "image": "product1.jpg", "category": "Electronics"},
    {"id": 2, "title": "Gaming Mouse", "price": 899.00, "desc": "Ergonomic gaming mouse with DPI adjustment.", "image": "product2.jpg", "category": "Electronics"},
    {"id": 3, "title": "Cotton T-Shirt", "price": 499.00, "desc": "Comfortable cotton t-shirt, multiple sizes.", "image": "product3.jpg", "category": "Fashion"},
    {"id": 4, "title": "Stainless Steel Bottle", "price": 349.00, "desc": "Leakproof insulated bottle, 750ml.", "image": "product4.jpg", "category": "Home"},
    {"id": 5, "title": "Bluetooth Speaker", "price": 1299.00, "desc": "Portable speaker with deep bass and long battery life.", "image": "product5.jpg", "category": "Electronics"},
    {"id": 6, "title": "Running Shoes", "price": 2599.00, "desc": "Lightweight running shoes with breathable mesh.", "image": "product6.jpg", "category": "Fashion"},
    {"id": 7, "title": "LED Desk Lamp", "price": 799.00, "desc": "Adjustable LED lamp with multiple brightness levels.", "image": "product7.jpg", "category": "Home"},
    {"id": 8, "title": "Smart Watch", "price": 3999.00, "desc": "Smart watch with heart-rate monitor and notifications.", "image": "product8.jpg", "category": "Electronics"}
]

@app.context_processor
def inject_user():
    return dict(logged_in=('username' in session), username=session.get('username'))

@app.route('/')
def index():
    q = request.args.get('q', '').lower().strip()
    category = request.args.get('category', '').strip()
    products = PRODUCTS
    if q:
        products = [p for p in products if q in p['title'].lower() or q in p['desc'].lower()]
    if category:
        products = [p for p in products if p['category'].lower() == category.lower()]
    categories = sorted(list({p['category'] for p in PRODUCTS}))
    return render_template('index.html', products=products, q=q, categories=categories)

@app.route('/product/<int:pid>')
def product_detail(pid):
    p = next((x for x in PRODUCTS if x['id'] == pid), None)
    if not p:
        flash("Product not found.")
        return redirect(url_for('index'))
    return render_template('product.html', product=p)

@app.route('/login', methods=['GET', 'POST'])
def login():
    if request.method == 'POST':
        uname = request.form.get('username', '').strip()
        pwd = request.form.get('password', '')
        if USERS.get(uname) and USERS[uname] == pwd:
            session['username'] = uname
            flash('Logged in successfully.')
            return redirect(url_for('index'))
        else:
            flash('Invalid username or password.', 'error')
    return render_template('login.html')

@app.route('/logout')
def logout():
    session.pop('username', None)
    flash('Logged out.')
    return redirect(url_for('index'))

if __name__ == '__main__':
    app.run(debug=True)
