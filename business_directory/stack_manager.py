from typing import List
from models import Business


class BusinessStack:
    """
    Stack data structure for managing Business objects.
    
    Implements LIFO (Last In, First Out) principles using Python lists.
    Each business is added to the top (end) of the stack.
    """
    
    def __init__(self):
        """
        Initialize an empty BusinessStack.
        """
        self._stack = []
    
    def add_business(self, business: Business) -> None:
        """
        Add a business to the top of the stack.
        
        Args:
            business (Business): The business object to add
        """
        self._stack.append(business)
    
    def get_all(self) -> list[Business]:
        """
        Get all businesses from the stack.
        
        Returns:
            list[Business]: All businesses in the stack (oldest first)
        """
        return self._stack
    
    def get_recent(self, count: int = 5) -> list[Business]:
        """
        Get the most recently added businesses.
        
        Args:
            count (int): Number of recent businesses to return (default: 5)
        
        Returns:
            list[Business]: Most recent businesses (newest first)
        """
        return self._stack[-count:] if self._stack else []
    
    def is_empty(self) -> bool:
        """
        Check if the stack is empty.
        
        Returns:
            bool: True if stack is empty, False otherwise
        """
        return len(self._stack) == 0
    
    def size(self) -> int:
        """
        Get the current size of the stack.
        
        Returns:
            int: Number of businesses in the stack
        """
        return len(self._stack)
    
    def pop_business(self) -> Business:
        """
        Remove and return the most recently added business.
        
        Returns:
            Business: The most recently added business
            
        Raises:
            IndexError: If the stack is empty
        """
        if self.is_empty():
            raise IndexError("Cannot pop from an empty stack")
        return self._stack.pop()
    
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
    
    def total_businesses(self) -> int:
        """
        Get the total number of businesses currently stored.
        
        Returns:
            int: Total number of businesses in the stack
        """
        return len(self._stack)
