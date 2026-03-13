from flask import Flask, render_template, request, redirect
from models import Business
from stack_manager import BusinessStack

app = Flask(__name__)

# Global instance of BusinessStack to store businesses
business_stack = BusinessStack()

@app.route('/')
def home():
    """Home page - Show all businesses."""
    businesses = business_stack.get_all()
    total_count = business_stack.total_businesses()
    return render_template('index.html', businesses=businesses, total_businesses=total_count)

@app.route('/add', methods=['GET', 'POST'])
def add_business():
    """Add a new business."""
    if request.method == 'POST':
        # Get form data
        name = request.form['name'].strip()
        category = request.form['category'].strip()
        location = request.form['location'].strip()
        owner = request.form['owner'].strip()
        
        # Basic validation
        if not all([name, category, location, owner]):
            return render_template('add_business.html', error='Please fill in all required fields.')
        
        # Create Business object and add to stack
        business = Business(name=name, category=category, location=location, owner=owner)
        business_stack.add_business(business)
        
        return redirect('/')
    
    # GET request - show form
    return render_template('add_business.html')

@app.route('/recent')
def recent():
    """Show recently added businesses."""
    businesses = business_stack.get_recent()
    return render_template('recent.html', businesses=businesses)

if __name__ == '__main__':
    app.run(debug=True)
