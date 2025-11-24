# UML Class Diagram

```mermaid
classDiagram
    class IDatabase {
        <<abstract>>
        +getID() str
        +exists(key: str) bool
        +get(key: str) str
    }
    
    class Database {
        -_filename: str
        -_file: file
        +getID() str
        +exists(key: str) bool
        +get(key: str) str
        +__init__(filename: str)
        +__del__()
    }
    
    class CacheDB {
        -_database: IDatabase
        -_cache: list
        +SIZE: int = 5
        +getID() str
        +exists(key: str) bool
        +get(key: str) str
        +inspect() str
        -_find_in_cache(key: str) int
        -_update_cache_order(index: int)
        -_add_to_cache(key: str, value: str)
    }
    
    class SecureDB {
        -_database: IDatabase
        -_user_database: IDatabase
        -_authenticated: bool
        +getID() str
        +exists(key: str) bool
        +get(key: str) str
        -_authenticate()
        -_ensure_authenticated()
    }
    
    IDatabase <|.. Database
    IDatabase <|.. CacheDB
    IDatabase <|.. SecureDB
    CacheDB --> IDatabase : wraps
    SecureDB --> IDatabase : wraps (database)
    SecureDB --> IDatabase : wraps (user_database)
```

## Diagram Explanation

- **IDatabase**: Abstract interface that all database implementations must follow
- **Database**: Concrete implementation that reads from files
- **CacheDB**: Proxy that wraps an IDatabase and adds caching functionality
- **SecureDB**: Proxy that wraps an IDatabase and adds authentication

The proxies can be chained together, for example: `CacheDB(SecureDB(Database(...)))`


