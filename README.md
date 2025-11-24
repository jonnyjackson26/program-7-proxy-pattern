# Proxy Pattern Implementation

This project demonstrates the Proxy design pattern through a database system that supports caching and authentication.

## Overview

The implementation consists of:
- **IDatabase**: Interface defining database operations
- **Database**: Concrete implementation that reads from files
- **CacheDB**: Proxy that adds MRU (Most Recently Used) caching
- **SecureDB**: Proxy that adds authentication requirements

## Components

### IDatabase Interface
Abstract base class defining the contract for all database implementations:
- `getID()`: Returns the database identifier
- `exists(key)`: Checks if a key exists
- `get(key)`: Retrieves the value for a key

### Database Class
Concrete implementation that reads key-value pairs from a file:
- File format: `<key> <value>` on each line
- Keys do not contain spaces; values can
- File remains open for the lifetime of the object
- Each access operation reads directly from the file (no caching)
- Throws `RuntimeError` if key not found or file doesn't exist

### CacheDB Proxy
Wraps any `IDatabase` and adds a Most-Recently-Used cache:
- Cache size: 5 entries
- When cache is full, least recently used entry is evicted
- `get()` operations check cache first, then database
- `exists()` operations check cache first, but don't add to cache
- Includes `inspect()` method to view cache contents (for debugging)

### SecureDB Proxy
Wraps any `IDatabase` and requires authentication:
- Uses lazy authentication (only authenticates on first access)
- Requires username and password from user database
- Both `get()` and `exists()` are secured
- Throws `RuntimeError` if authentication fails

## File Structure

```
proxy_pattern/
├── idatabase.py       # IDatabase interface
├── database.py        # Database concrete implementation
├── cachedb.py         # CacheDB proxy
├── securedb.py        # SecureDB proxy
├── database_test.py   # Test driver
├── db.dat            # Main database file
├── userdb.dat        # User authentication database
└── README.md         # This file
```

## Usage

Run the test driver:
```bash
python database_test.py
```

The test driver will:
1. Test the basic `Database` class
2. Test `SecureDB` wrapping a `Database` (will prompt for username/password)
3. Test `CacheDB` wrapping a `SecureDB` (demonstrates caching)
4. Show cache contents using `inspect()`
5. Test error handling for non-existent files

## Input Files

### db.dat
Contains the main database entries:
```
one the first value
two the second value
three the third value
four the fourth value
five the fifth value
six the sixth value
```

### userdb.dat
Contains username/password pairs for authentication:
```
chuck foo
alice bar
bob password123
```

## Expected Output

The program will output values retrieved from the database, cache hit messages, and error messages. When using `SecureDB`, you'll be prompted to enter a username and password (use "chuck" / "foo" as shown in the example).

## Design Notes

- Proxies can be chained: `CacheDB(SecureDB(Database(...)))`
- Each proxy implements the `IDatabase` interface, allowing transparent substitution
- The `Database` class reads from files on every access (no internal caching)
- `CacheDB` only caches values retrieved via `get()`, not `exists()`
- `SecureDB` uses lazy authentication to avoid prompting until needed


