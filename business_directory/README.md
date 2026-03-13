# Local Business Directory

A simple Flask web application that allows users to view, add, and search for local businesses in their community.

## Features

- **View Businesses**: Browse a complete list of local businesses
- **Add Business**: Submit new businesses through an HTML form
- **Recent Businesses**: View the most recently added businesses
- **Search**: Search businesses by name, category, or description
- **Category Filtering**: Filter businesses by specific categories
- **Responsive Design**: Mobile-friendly interface

## Project Structure

```
business_directory/
├── app.py                 # Main Flask application with routes
├── models.py              # Business data model
├── stack_manager.py       # Business management logic
├── templates/             # HTML templates
│   ├── index.html         # Home page with business listings
│   ├── add_business.html  # Form to add new businesses
│   └── recent.html        # Recently added businesses page
└── README.md              # This file
```

## Technology Stack

- **Backend**: Flask (Python web framework)
- **Frontend**: HTML5 with custom CSS
- **Data Storage**: In-memory Python data structures
- **Styling**: Custom CSS with modern design principles

## Installation

### Prerequisites

- Python 3.7 or higher
- pip (Python package manager)

### Setup Instructions

1. **Clone or download the project** to your local machine

2. **Navigate to the project directory**:
   ```bash
   cd business_directory
   ```

3. **Install Flask**:
   ```bash
   pip install flask
   ```

4. **Run the application**:
   ```bash
   python app.py
   ```

5. **Open your web browser** and navigate to:
   ```
   http://localhost:5000
   ```

## Usage

### Adding a Business

1. Click the "➕ Add Business" button on the home page
2. Fill out the form with business information:
   - Business Name (required)
   - Category (required)
   - Address (required)
   - Phone (required)
   - Email (required)
   - Website (optional)
   - Description (required)
3. Click "➕ Add Business" to submit

### Viewing Businesses

- **Home Page**: Shows all businesses in alphabetical order
- **Recent Page**: Displays the most recently added businesses
- **Search**: Use the search bar to find specific businesses
- **Categories**: Click on category tags to filter by business type

### Sample Data

The application comes pre-loaded with sample businesses:
- Ahmad's Cafe (Restaurant)
- Tech Repair Shop (Technology)
- Green Grocer (Grocery)

## API Endpoints

| Route | Method | Description |
|-------|--------|-------------|
| `/` | GET | Display all businesses |
| `/add` | GET/POST | Add a new business |
| `/recent` | GET | Show recent businesses |
| `/search` | GET | Search businesses |
| `/business/<id>` | GET | View business details |
| `/category/<category>` | GET | Filter by category |

## Data Management

This application uses **in-memory data storage**, meaning:
- Data is stored in Python lists during runtime
- Data is **lost when the application restarts**
- No external database is required
- Perfect for demonstration and development purposes

## Customization

### Adding New Categories

Edit the `add_business.html` template to add more category options in the select dropdown.

### Styling

All styles are embedded in the HTML templates using `<style>` tags. You can modify the CSS to customize the appearance.

### Business Fields

To add new fields to the business model:
1. Update the `Business` dataclass in `models.py`
2. Modify the form in `add_business.html`
3. Update the `add_business()` method in `stack_manager.py`
4. Adjust the template rendering in `index.html`

## Security Notes

- This is a demonstration application with basic security
- In production, consider:
  - Using a proper database (SQLite, PostgreSQL, etc.)
  - Implementing user authentication
  - Adding CSRF protection
  - Input validation and sanitization
  - Rate limiting for form submissions

## Troubleshooting

### Common Issues

1. **Port already in use**: Change the port in `app.py`:
   ```python
   app.run(debug=True, host='0.0.0.0', port=5001)
   ```

2. **Module not found**: Ensure Flask is installed:
   ```bash
   pip install flask
   ```

3. **Template not found**: Make sure you're running the app from the `business_directory` directory

## Development

### Running in Debug Mode

The application runs in debug mode by default, which provides:
- Automatic reloading on code changes
- Detailed error messages
- Interactive debugger

### Adding New Features

1. **New routes**: Add to `app.py`
2. **Business logic**: Add to `stack_manager.py`
3. **Data models**: Update `models.py`
4. **UI changes**: Modify templates in the `templates/` folder

## License

This project is provided for educational purposes. Feel free to modify and use it as needed.

## Contributing

To contribute to this project:
1. Fork the repository
2. Create a feature branch
3. Make your changes
4. Test thoroughly
5. Submit a pull request

---

**Happy Coding! 🚀**
