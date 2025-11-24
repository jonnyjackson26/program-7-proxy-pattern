from idatabase import IDatabase


class CacheDB(IDatabase):
    """
    Proxy that wraps an IDatabase and implements a Most-Recently-Used (MRU) cache.
    The cache stores up to SIZE (5) entries. When the cache is full and a new
    entry is added, the least recently used entry is removed.
    """
    
    SIZE = 5
    
    def __init__(self, database):
        """
        Initializes the cache proxy with a wrapped database.
        
        Args:
            database (IDatabase): The database to wrap and cache
        """
        self._database = database
        # Cache is a list of (key, value) tuples, ordered by most recent use
        # Most recently used is at the front
        self._cache = []
    
    def getID(self):
        """
        Returns the ID of the wrapped database.
        
        Returns:
            str: The database identifier
        """
        return self._database.getID()
    
    def _find_in_cache(self, key):
        """
        Finds a key in the cache and returns its index.
        
        Args:
            key (str): The key to search for
            
        Returns:
            int: The index of the key in the cache, or -1 if not found
        """
        for i, (cached_key, _) in enumerate(self._cache):
            if cached_key == key:
                return i
        return -1
    
    def _update_cache_order(self, index):
        """
        Moves the entry at the given index to the front of the cache
        (making it the most recently used).
        
        Args:
            index (int): The index of the entry to move to the front
        """
        if index >= 0 and index < len(self._cache):
            entry = self._cache.pop(index)
            self._cache.insert(0, entry)
    
    def _add_to_cache(self, key, value):
        """
        Adds a key-value pair to the cache. If the cache is full,
        removes the least recently used entry (last in list).
        
        Args:
            key (str): The key to add
            value (str): The value to add
        """
        # If cache is full, remove the least recently used (last item)
        if len(self._cache) >= self.SIZE:
            self._cache.pop()
        
        # Add new entry at the front (most recently used)
        self._cache.insert(0, (key, value))
    
    def exists(self, key):
        """
        Checks if a key exists. First checks the cache, then the database.
        If found in cache, updates the MRU order. If found in database,
        does NOT add to cache (since exists() doesn't return the value).
        
        Args:
            key (str): The key to check for existence
            
        Returns:
            bool: True if the key exists, False otherwise
        """
        # Check cache first
        cache_index = self._find_in_cache(key)
        if cache_index >= 0:
            # Found in cache, update MRU order
            self._update_cache_order(cache_index)
            return True
        
        # Not in cache, check the database
        return self._database.exists(key)
    
    def get(self, key):
        """
        Retrieves the value for a key. First checks the cache, then the database.
        If found in cache, updates the MRU order. If found in database,
        adds it to the cache.
        
        Args:
            key (str): The key to retrieve the value for
            
        Returns:
            str: The value associated with the key
            
        Raises:
            RuntimeError: If the key does not exist in the database
        """
        # Check cache first
        cache_index = self._find_in_cache(key)
        if cache_index >= 0:
            # Found in cache, update MRU order and return value
            self._update_cache_order(cache_index)
            print(f'found key "{key}" in cache')
            return self._cache[0][1]
        
        # Not in cache, get from database
        value = self._database.get(key)
        
        # Add to cache
        self._add_to_cache(key, value)
        
        return value
    
    def inspect(self):
        """
        Returns a string representation of the cache contents in MRU order.
        This method is for debugging/demonstration purposes only and is not
        part of the IDatabase interface.
        
        Returns:
            str: A formatted string showing all keys in the cache in order
        """
        if not self._cache:
            return ""
        
        result = ""
        for key, _ in self._cache:
            result += f"[{key}], "
        
        return result


