# Local Business Directory

A simple Flask web application that allows users to view and add local businesses to a community directory using object-oriented programming and stack data structures.

## Features

- **View Businesses**: Browse all local businesses in a clean, responsive interface
- **Add Business**: Submit new businesses through an HTML form with validation
- **Recent Businesses**: View the most recently added businesses in chronological order
- **Object-Oriented Design**: Uses proper Python OOP principles with Business class
- **Stack Data Structure**: Implements BusinessStack for managing business objects
- **Responsive Design**: Mobile-friendly interface with modern CSS styling

## Technologies Used

- **Backend**: Flask (Python web framework)
- **Frontend**: HTML5 with custom CSS
- **Data Storage**: In-memory Python stack data structure
- **Programming**: Object-Oriented Python with dataclasses
- **Styling**: Custom CSS with gradient designs and hover effects

## Project Structure

```
business_directory/
├── app.py                 # Main Flask application with routes
├── models.py              # Business OOP class with datetime
├── stack_manager.py       # BusinessStack data structure
├── templates/             # HTML templates
│   ├── index.html         # Home page with business listings
│   ├── add_business.html  # Form to add new businesses
│   └── recent.html        # Recently added businesses page
└── README.md              # This file
```

## How to Run the Flask App Locally

### 1. Install Python

Make sure you have Python 3.7 or higher installed on your system.

### 2. Install Flask

Install Flask using pip:
```bash
pip install flask
```

### 3. Run the App

Navigate to the project directory and run the Flask application:
```bash
cd business_directory
python app.py
```

### 4. Open Browser

Open your web browser and navigate to:
```
http://127.0.0.1:5000
```

## Usage

### Adding a Business

1. Click the "Add Business" button on the home page
2. Fill out the form with business information:
   - Business Name (required)
   - Category (required)
   - Location (required)
   - Owner (required)
3. Click "Add Business" to submit

### Viewing Businesses

- **Home Page**: Shows all businesses added to the directory
- **Recent Page**: Displays the most recently added businesses first
- **Navigation**: Use the navigation links to move between pages

## Data Management

This application uses **in-memory data storage** with a stack data structure:
- Data is stored in Python lists during runtime
- Data is **lost when the application restarts**
- No external database is required
- Perfect for demonstration and learning purposes

## Technical Implementation

### Business Class (models.py)
- Object-oriented Python class with proper attributes
- Uses datetime module for timestamp tracking
- Includes display() method for formatted output

### BusinessStack (stack_manager.py)
- Stack data structure implementation using Python lists
- LIFO (Last In, First Out) principles
- Methods: add_business(), get_all(), get_recent()

### Flask Routes (app.py)
- `/` - Home page showing all businesses
- `/add` - Form to add new businesses (GET/POST)
- `/recent` - Most recently added businesses

## Troubleshooting

### Common Issues

1. **Port already in use**: Change the port in `app.py`:
   ```python
   app.run(debug=True, port=5001)
   ```

2. **Module not found**: Ensure Flask is installed:
   ```bash
   pip install flask
   ```

3. **Template not found**: Make sure you're running the app from the `business_directory` directory

## Development

### Adding New Features

1. **New routes**: Add to `app.py`
2. **Business logic**: Add to `stack_manager.py`
3. **Data models**: Update `models.py`
4. **UI changes**: Modify templates in the `templates/` folder

### Customization

- **Categories**: Edit the dropdown options in `add_business.html`
- **Styling**: Modify CSS in the HTML templates
- **Business Fields**: Update the Business class and corresponding forms

---

**Happy Coding! 🚀**
