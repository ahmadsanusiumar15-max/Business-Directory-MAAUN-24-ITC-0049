from flask import Flask, render_template, request, redirect, url_for, flash
from stack_manager import BusinessManager

app = Flask(__name__)
app.secret_key = 'your-secret-key-here'  # Change this in production

# Initialize the business manager
business_manager = BusinessManager()

@app.route('/')
def index():
    """Home page - Display all businesses."""
    businesses = business_manager.get_all_businesses()
    return render_template('index.html', businesses=businesses)

@app.route('/add', methods=['GET', 'POST'])
def add_business():
    """Add a new business."""
    if request.method == 'POST':
        try:
            name = request.form['name'].strip()
            category = request.form['category'].strip()
            address = request.form['address'].strip()
            phone = request.form['phone'].strip()
            email = request.form['email'].strip()
            website = request.form['website'].strip()
            description = request.form['description'].strip()
            
            # Basic validation
            if not all([name, category, address, phone, email, description]):
                flash('Please fill in all required fields.', 'error')
                return render_template('add_business.html')
            
            business = business_manager.add_business(
                name=name,
                category=category,
                address=address,
                phone=phone,
                email=email,
                website=website,
                description=description
            )
            
            flash(f'Business "{name}" has been successfully added!', 'success')
            return redirect(url_for('index'))
            
        except Exception as e:
            flash(f'An error occurred: {str(e)}', 'error')
            return render_template('add_business.html')
    
    return render_template('add_business.html')

@app.route('/recent')
def recent_businesses():
    """Display recently added businesses."""
    recent = business_manager.get_recent_businesses(limit=10)
    return render_template('recent.html', businesses=recent)

@app.route('/search')
def search():
    """Search businesses."""
    query = request.args.get('q', '').strip()
    if query:
        results = business_manager.search_businesses(query)
    else:
        results = []
    
    return render_template('index.html', businesses=results, search_query=query)

@app.route('/business/<int:business_id>')
def business_detail(business_id):
    """Display details of a specific business."""
    business = business_manager.get_business_by_id(business_id)
    if business:
        return render_template('business_detail.html', business=business)
    else:
        flash('Business not found.', 'error')
        return redirect(url_for('index'))

@app.route('/category/<category>')
def by_category(category):
    """Display businesses by category."""
    businesses = business_manager.get_businesses_by_category(category)
    return render_template('index.html', businesses=businesses, category=category)

if __name__ == '__main__':
    app.run(debug=True, host='0.0.0.0', port=5000)
