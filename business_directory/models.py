from dataclasses import dataclass
from datetime import datetime
from typing import List, Optional


@dataclass
class Business:
    """Represents a local business in the directory."""
    id: int
    name: str
    category: str
    address: str
    phone: str
    email: str
    website: Optional[str]
    description: str
    created_at: datetime
    
    def to_dict(self) -> dict:
        """Convert Business object to dictionary for template rendering."""
        return {
            'id': self.id,
            'name': self.name,
            'category': self.category,
            'address': self.address,
            'phone': self.phone,
            'email': self.email,
            'website': self.website,
            'description': self.description,
            'created_at': self.created_at.strftime('%Y-%m-%d %H:%M:%S')
        }
