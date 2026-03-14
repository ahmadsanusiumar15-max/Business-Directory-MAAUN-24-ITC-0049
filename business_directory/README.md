# Local Business Directory

A simple Flask web application that allows users to view and add local businesses to a community directory using object-oriented programming and stack data structures.

## Project Overview

This project demonstrates fundamental web development concepts including:
- **Flask Web Framework**: Building dynamic web applications with Python
- **Object-Oriented Programming**: Creating reusable Business objects
- **Stack Data Structure**: Managing business data using LIFO principles
- **Responsive Web Design**: Mobile-friendly interface with modern CSS
- **Template Engine**: Using Jinja2 for dynamic content rendering

## Features

### Core Functionality
- **📋 View Businesses**: Browse all local businesses in a clean, responsive interface
- **➕ Add Business**: Submit new businesses through validated HTML form
- **🕐 Recent Businesses**: View most recently added businesses in chronological order
- **🆔 Unique IDs**: Each business gets a unique identifier automatically
- **📊 Statistics**: Display total number of registered businesses
- **🧭 Navigation**: Easy navigation between all pages

### User Experience
- **🎨 Visual Categories**: Color-coded badges for different business types
- **📱 Responsive Design**: Works seamlessly on mobile and desktop
- **✨ Modern Styling**: Clean gradients and hover effects
- **🔍 Quick Search**: Easy identification of business types
- **⚡ Real-time Updates**: Immediate reflection of changes

## Project Structure

```
business_directory/
├── app.py                 # Main Flask application with routes
├── models.py              # Business OOP class with unique ID system
├── stack_manager.py       # BusinessStack data structure with counter
├── templates/             # HTML templates with Bootstrap styling
│   ├── index.html         # Home page with business listings
│   ├── add_business.html  # Form to add new businesses
│   └── recent.html        # Recently added businesses page
└── README.md              # This documentation file
```

### File Descriptions

**app.py**
- Flask application with three main routes
- Handles GET/POST requests for adding businesses
- Integrates with BusinessStack for data management
- Renders templates with dynamic data

**models.py**
- Business class with object-oriented design
- Unique ID system using class variable counter
- Automatic timestamp generation with datetime
- Formatted display method for business information

**stack_manager.py**
- BusinessStack implementation using Python lists
- LIFO (Last In, First Out) data structure
- Methods for adding, retrieving, and counting businesses

**templates/**
- Bootstrap-based responsive HTML templates
- Consistent navigation across all pages
- Color-coded category badges with gradients
- Modern styling with hover effects

## Technologies Used

### Backend Technologies
- **Python 3.7+**: Core programming language
- **Flask**: Lightweight web framework for routing and templates
- **Jinja2**: Template engine for dynamic content
- **Datetime**: Module for timestamp generation

### Frontend Technologies
- **HTML5**: Semantic markup structure
- **Bootstrap 5.3.0**: Responsive CSS framework
- **Custom CSS**: Enhanced styling with gradients and animations
- **JavaScript**: Bootstrap JS for interactive components

### Data Management
- **In-Memory Storage**: Python lists for data persistence
- **Stack Structure**: LIFO principles for business management
- **No Database**: Simplified deployment and learning curve

## How to Run the App

### Prerequisites
- **Python 3.7+**: Ensure Python is installed on your system
- **pip**: Python package manager for Flask installation

### Step 1: Install Flask
Open your terminal or command prompt and install Flask:
```bash
pip install flask
```

### Step 2: Navigate to Project
Change to the project directory:
```bash
cd business_directory
```

### Step 3: Run the Application
Start the Flask development server:
```bash
python app.py
```

### Step 4: Access in Browser
Open your web browser and navigate to:
```
http://127.0.0.1:5000
```

## Example Screenshots

### Homepage View
- **Business Listings**: Grid layout with business cards
- **Category Badges**: Color-coded by business type
- **Navigation Bar**: Easy access to all sections
- **Total Counter**: Shows number of registered businesses

### Add Business Form
- **Clean Form**: Organized input fields with validation
- **Category Selection**: Dropdown with multiple business types
- **Responsive Design**: Works on all device sizes

### Recent Businesses Page
- **Chronological Order**: Most recent businesses displayed first
- **NEW Badges**: Visual indicators for recent additions
- **Statistics Display**: Count of recent businesses

## Usage Guide

### Adding Your First Business
1. Navigate to the homepage
2. Click the "➕ Add Business" button
3. Fill in the required information:
   - Business Name (e.g., "Ahmad's Cafe")
   - Category (e.g., "Restaurant")
   - Location (e.g., "123 Main Street, City")
   - Owner (e.g., "John Smith")
4. Click "➕ Add Business" to submit

### Viewing Business Directory
1. **Homepage**: See all businesses in a responsive grid
2. **Recent Page**: View latest additions first
3. **Navigation**: Use the top navigation bar to switch pages
4. **Categories**: Look for color-coded badges to identify business types

### Understanding the Code Structure
- **Business Class**: Each business is an object with properties
- **BusinessStack**: Manages all business objects using stack principles
- **Flask Routes**: Handle web requests and render templates
- **Templates**: HTML files with Jinja2 for dynamic content

## Development Notes

### Learning Objectives
This project is designed to teach:
- **Web Development**: Flask routing and template rendering
- **Object-Oriented Programming**: Class design and inheritance
- **Data Structures**: Stack implementation and management
- **Frontend Design**: Responsive web layouts with Bootstrap
- **Version Control**: Git workflow and project management

### Extension Ideas
- **Search Functionality**: Filter businesses by name or category
- **Business Details**: Individual pages for each business
- **Database Integration**: SQLite or PostgreSQL for persistence
- **User Accounts**: Registration and authentication system
- **Admin Panel**: Business management interface

---

**Happy Coding! 🚀**
