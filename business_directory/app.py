from flask import Flask, render_template, request, redirect
from models import Business
from stack_manager import BusinessStack

# Initialize Flask application
app = Flask(__name__)

# Global instance of BusinessStack to store businesses
business_stack = BusinessStack()


@app.route('/')
def home():
    """
    Home page route - Display all businesses.
    
    Returns:
        Rendered template with all businesses and total count
    """
    businesses = business_stack.get_all()
    total_count = business_stack.total_businesses()
    return render_template('index.html', businesses=businesses, total_businesses=total_count)


@app.route('/add', methods=['GET', 'POST'])
def add_business():
    """
    Add business route - Handle both GET and POST requests.
    
    GET: Display the add business form
    POST: Process form data and add new business
    
    Returns:
        Redirect to home page on successful addition
        Rendered template with error message on validation failure
    """
    if request.method == 'POST':
        # Get and validate form data
        name = request.form['name'].strip()
        category = request.form['category'].strip()
        location = request.form['location'].strip()
        owner = request.form['owner'].strip()
        
        # Validate required fields
        if not all([name, category, location, owner]):
            return render_template('add_business.html', error='Please fill in all required fields.')
        
        # Create new business and add to stack
        business = Business(name, category, location, owner)
        business_stack.add_business(business)
        
        return redirect('/')
    
    # GET request - display the add business form
    return render_template('add_business.html')


@app.route('/recent')
def recent():
    """
    Recent businesses route - Display most recently added businesses.
    
    Returns:
        Rendered template with most recent businesses
    """
    businesses = business_stack.get_recent()
    return render_template('recent.html', businesses=businesses)


# Run the Flask application
if __name__ == '__main__':
    app.run(debug=True, host='0.0.0.0', port=5000)
