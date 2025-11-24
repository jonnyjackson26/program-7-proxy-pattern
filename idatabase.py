from abc import ABC, abstractmethod


class IDatabase(ABC):
    """
    Interface for database operations.
    Defines the contract that all database implementations must follow.
    """
    
    @abstractmethod
    def getID(self):
        """
        Returns the unique identifier for this database.
        
        Returns:
            str: The database identifier (typically the filename)
        """
        pass
    
    @abstractmethod
    def exists(self, key):
        """
        Checks if a key exists in the database.
        
        Args:
            key (str): The key to check for existence
            
        Returns:
            bool: True if the key exists, False otherwise
        """
        pass
    
    @abstractmethod
    def get(self, key):
        """
        Retrieves the value associated with a key.
        
        Args:
            key (str): The key to retrieve the value for
            
        Returns:
            str: The value associated with the key
            
        Raises:
            RuntimeError: If the key does not exist in the database
        """
        pass


