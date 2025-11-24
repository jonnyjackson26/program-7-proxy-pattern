from idatabase import IDatabase


class SecureDB(IDatabase):
    """
    Proxy that wraps an IDatabase and requires authentication before allowing access.
    Uses lazy authentication - only authenticates on the first access attempt.
    Both get() and exists() methods are secured and require authentication.
    """
    
    def __init__(self, database, user_database):
        """
        Initializes the secure proxy with a wrapped database and a user database.
        
        Args:
            database (IDatabase): The database to wrap and secure
            user_database (IDatabase): The database containing username/password pairs
        """
        self._database = database
        self._user_database = user_database
        self._authenticated = False
    
    def getID(self):
        """
        Returns the ID of the wrapped database.
        
        Returns:
            str: The database identifier
        """
        return self._database.getID()
    
    def _authenticate(self):
        """
        Prompts the user for username and password and verifies them
        against the user database. Sets _authenticated flag on success.
        
        Raises:
            RuntimeError: If authentication fails (invalid username or password)
        """
        username = input("Enter username: ")
        password = input("Enter password: ")
        
        # Check if username exists in user database
        if not self._user_database.exists(username):
            raise RuntimeError("Authentication failed")
        
        # Get the password for this username
        stored_password = self._user_database.get(username)
        
        # Verify password matches
        if stored_password != password:
            raise RuntimeError("Authentication failed")
        
        # Authentication successful
        self._authenticated = True
    
    def _ensure_authenticated(self):
        """
        Ensures the user is authenticated. If not authenticated yet,
        performs authentication. This implements lazy authentication.
        
        Raises:
            RuntimeError: If authentication fails
        """
        if not self._authenticated:
            self._authenticate()
    
    def exists(self, key):
        """
        Checks if a key exists. Requires authentication before allowing access.
        
        Args:
            key (str): The key to check for existence
            
        Returns:
            bool: True if the key exists, False otherwise
            
        Raises:
            RuntimeError: If authentication fails
        """
        self._ensure_authenticated()
        return self._database.exists(key)
    
    def get(self, key):
        """
        Retrieves the value for a key. Requires authentication before allowing access.
        
        Args:
            key (str): The key to retrieve the value for
            
        Returns:
            str: The value associated with the key
            
        Raises:
            RuntimeError: If authentication fails or if the key does not exist
        """
        self._ensure_authenticated()
        return self._database.get(key)


