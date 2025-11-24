from idatabase import IDatabase


class Database(IDatabase):
    """
    Concrete implementation of IDatabase that reads data from a file.
    The file format is: <key> <value> on each line.
    Keys do not contain spaces, but values can.
    The file remains open for the lifetime of the object.
    """
    
    def __init__(self, filename):
        """
        Initializes the database by opening the specified file.
        
        Args:
            filename (str): The name of the database file to open
            
        Raises:
            RuntimeError: If the file does not exist
        """
        self._filename = filename
        try:
            self._file = open(filename, 'r')
        except FileNotFoundError:
            raise RuntimeError(f"{filename} does not exist")
    
    def getID(self):
        """
        Returns the database identifier (the filename).
        
        Returns:
            str: The filename used for this database
        """
        return self._filename
    
    def exists(self, key):
        """
        Checks if a key exists in the database by searching the file.
        This method reads from the file each time it's called.
        
        Args:
            key (str): The key to check for existence
            
        Returns:
            bool: True if the key exists, False otherwise
        """
        # Reset file pointer to beginning
        self._file.seek(0)
        
        # Search through the file line by line
        for line in self._file:
            line = line.strip()
            if not line:
                continue
            
            # Split on first space to separate key from value
            parts = line.split(' ', 1)
            if len(parts) >= 1 and parts[0] == key:
                return True
        
        return False
    
    def get(self, key):
        """
        Retrieves the value for a key by searching the file.
        This method reads from the file each time it's called.
        
        Args:
            key (str): The key to retrieve the value for
            
        Returns:
            str: The value associated with the key
            
        Raises:
            RuntimeError: If the key does not exist in the database
        """
        # Reset file pointer to beginning
        self._file.seek(0)
        
        # Search through the file line by line
        for line in self._file:
            line = line.strip()
            if not line:
                continue
            
            # Split on first space to separate key from value
            parts = line.split(' ', 1)
            if len(parts) >= 1 and parts[0] == key:
                # Return the value (everything after the first space)
                if len(parts) == 2:
                    return parts[1]
                else:
                    return ""  # Key exists but has no value
        
        # Key not found
        raise RuntimeError(f"No such record: {key}")
    
    def __del__(self):
        """
        Closes the file when the object is destroyed.
        """
        if hasattr(self, '_file') and self._file:
            self._file.close()


