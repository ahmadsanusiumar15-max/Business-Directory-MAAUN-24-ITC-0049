from datetime import datetime
from typing import Optional


class Business:
    """Represents a local business in the directory using OOP principles."""
    
    # Class variable for unique ID generation
    id_counter = 1
    
    def __init__(self, name: str, category: str, location: str, owner: str):
        """
        Initialize a new Business instance.
        
        Args:
            name (str): The name of the business
            category (str): The business category/type
            location (str): The physical location/address
            owner (str): The name of the business owner
        """
        # Assign unique ID from class counter
        self.id = Business.id_counter
        
        self.name = name
        self.category = category
        self.location = location
        self.owner = owner
        self.created_at = datetime.now()
        
        # Increment the counter for next business
        Business.id_counter += 1
    
    def display(self) -> str:
        """
        Return a formatted string describing the business.
        
        Returns:
            str: Formatted description of the business
        """
        return (f"ID: {self.id}\n"
                f"Business: {self.name}\n"
                f"Category: {self.category}\n"
                f"Location: {self.location}\n"
                f"Owner: {self.owner}\n"
                f"Created: {self.created_at.strftime('%Y-%m-%d %H:%M:%S')}")
    
    def __str__(self) -> str:
        """String representation of the Business object."""
        return f"Business(id={self.id}, name='{self.name}', category='{self.category}', owner='{self.owner}')"
    
    def __repr__(self) -> str:
        """Official string representation of the Business object."""
        return f"Business(id={self.id}, name='{self.name}', category='{self.category}', location='{self.location}', owner='{self.owner}', created_at={self.created_at!r})"
