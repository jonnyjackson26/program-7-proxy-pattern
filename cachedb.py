from idatabase import IDatabase


class CacheDB(IDatabase):
    # proxy that adds a small mru cache around another db
    SIZE = 5

    def __init__(self, database):
        # wrap a db and keep a list for cache (mru at front)
        self._database = database
        self._cache = []

    def getID(self):
        # return wrapped db id
        return self._database.getID()

    def _find_in_cache(self, key):
        # return index of key in cache or -1
        for i, (cached_key, _) in enumerate(self._cache):
            if cached_key == key:
                return i
        return -1

    def _update_cache_order(self, index):
        # move entry at index to front (most recent)
        if index >= 0 and index < len(self._cache):
            entry = self._cache.pop(index)
            self._cache.insert(0, entry)

    def _add_to_cache(self, key, value):
        # add key/value to front and drop last if over size
        if len(self._cache) >= self.SIZE:
            self._cache.pop()
        self._cache.insert(0, (key, value))

    def exists(self, key):
        # check cache first, update mru on hit, otherwise ask db
        cache_index = self._find_in_cache(key)
        if cache_index >= 0:
            self._update_cache_order(cache_index)
            print(f'found key "{key}" in cache')
            return True
        return self._database.exists(key)

    def get(self, key):
        # try cache then db; add to cache on db hit
        cache_index = self._find_in_cache(key)
        if cache_index >= 0:
            self._update_cache_order(cache_index)
            print(f'found key "{key}" in cache')
            return self._cache[0][1]
        value = self._database.get(key)
        self._add_to_cache(key, value)
        return value

    def inspect(self):
        # return a short string showing keys in cache in mru order
        if not self._cache:
            return ""
        result = ""
        for key, _ in self._cache:
            result += f"[{key}], "
        return result


