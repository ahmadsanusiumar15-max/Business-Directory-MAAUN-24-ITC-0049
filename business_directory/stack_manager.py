from typing import List
from models import Business


class BusinessStack:
    """A stack data structure for managing Business objects using Python list."""
    
    def __init__(self):
        """Initialize an empty stack for storing Business objects."""
        self._stack: List[Business] = []
    
    def add_business(self, business: Business) -> None:
        """
        Push a business object onto the stack using append().
        
        Args:
            business (Business): The business object to add to the stack
        """
        self._stack.append(business)
    
    def get_all(self) -> List[Business]:
        """
        Return all businesses in the stack.
        
        Returns:
            List[Business]: All business objects currently in the stack
        """
        return self._stack.copy()
    
    def get_recent(self) -> List[Business]:
        """
        Return businesses ordered from most recent to oldest.
        Since stack uses append(), the last item is most recent.
        
        Returns:
            List[Business]: Businesses ordered from most recent to oldest
        """
        return self._stack[::-1]  # Reverse the stack to get most recent first
    
    def is_empty(self) -> bool:
        """
        Check if the stack is empty.
        
        Returns:
            bool: True if stack is empty, False otherwise
        """
        return len(self._stack) == 0
    
    def size(self) -> int:
        """
        Get the number of businesses in the stack.
        
        Returns:
            int: Number of businesses in the stack
        """
        return len(self._stack)
    
    def pop_business(self) -> Business:
        """
        Remove and return the most recent business (LIFO).
        
        Returns:
            Business: The most recently added business
            
        Raises:
            IndexError: If the stack is empty
        """
        if self.is_empty():
            raise IndexError("Cannot pop from an empty stack")
        return self._stack.pop()
    
    def total_businesses(self) -> int:
        """
        Get the total number of businesses currently stored.
        
        Returns:
            int: Total number of businesses in the stack
        """
        return len(self._stack)
    
    def peek(self) -> Business:
        """
        Return the most recent business without removing it.
        
        Returns:
            Business: The most recently added business
            
        Raises:
            IndexError: If the stack is empty
        """
        if self.is_empty():
            raise IndexError("Cannot peek at an empty stack")
        return self._stack[-1]
