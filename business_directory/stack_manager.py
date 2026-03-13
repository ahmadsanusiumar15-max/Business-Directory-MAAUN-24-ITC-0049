from datetime import datetime
from typing import List, Optional
from models import Business


class BusinessManager:
    """Manages business operations using in-memory data structures."""
    
    def __init__(self):
        self.businesses: List[Business] = []
        self.next_id = 1
        self._add_sample_data()
    
    def _add_sample_data(self):
        """Add some sample businesses for demonstration."""
        sample_businesses = [
            Business(
                id=self.next_id,
                name="Ahmad's Cafe",
                category="Restaurant",
                address="123 Main Street, Downtown",
                phone="+1-555-0101",
                email="ahmad@cafe.com",
                website="www.ahmadcafe.com",
                description="Cozy local cafe serving fresh coffee and pastries",
                created_at=datetime.now()
            ),
            Business(
                id=self.next_id + 1,
                name="Tech Repair Shop",
                category="Technology",
                address="456 Tech Avenue",
                phone="+1-555-0102",
                email="repair@techshop.com",
                website="www.techrepair.com",
                description="Professional computer and mobile device repair services",
                created_at=datetime.now()
            ),
            Business(
                id=self.next_id + 2,
                name="Green Grocer",
                category="Grocery",
                address="789 Market Street",
                phone="+1-555-0103",
                email="info@greengrocer.com",
                website=None,
                description="Fresh organic produce and local farm products",
                created_at=datetime.now()
            )
        ]
        
        self.businesses.extend(sample_businesses)
        self.next_id += 3
    
    def add_business(self, name: str, category: str, address: str, 
                    phone: str, email: str, website: Optional[str], 
                    description: str) -> Business:
        """Add a new business to the directory."""
        business = Business(
            id=self.next_id,
            name=name,
            category=category,
            address=address,
            phone=phone,
            email=email,
            website=website if website.strip() else None,
            description=description,
            created_at=datetime.now()
        )
        
        self.businesses.append(business)
        self.next_id += 1
        return business
    
    def get_all_businesses(self) -> List[Business]:
        """Get all businesses sorted by name."""
        return sorted(self.businesses, key=lambda b: b.name.lower())
    
    def get_recent_businesses(self, limit: int = 5) -> List[Business]:
        """Get recently added businesses sorted by creation date."""
        return sorted(self.businesses, key=lambda b: b.created_at, reverse=True)[:limit]
    
    def get_business_by_id(self, business_id: int) -> Optional[Business]:
        """Get a specific business by ID."""
        for business in self.businesses:
            if business.id == business_id:
                return business
        return None
    
    def get_businesses_by_category(self, category: str) -> List[Business]:
        """Get businesses filtered by category."""
        return [b for b in self.businesses if b.category.lower() == category.lower()]
    
    def search_businesses(self, query: str) -> List[Business]:
        """Search businesses by name, category, or description."""
        query_lower = query.lower()
        results = []
        
        for business in self.businesses:
            if (query_lower in business.name.lower() or 
                query_lower in business.category.lower() or 
                query_lower in business.description.lower()):
                results.append(business)
        
        return results
