from database import Database
from cachedb import CacheDB
from securedb import SecureDB


def test(db):
    """
    Tests a database implementation by performing various operations.
    
    Args:
        db: An IDatabase implementation to test
    """
    try:
        print(db.get("one"))
        print(db.get("two"))
        print(db.exists("two"))  # Call to exists
        print(db.get("three"))
        print(db.get("four"))
        print(db.get("four"))
        print(db.get("five"))
        print(db.get("six"))
        print(db.get("one"))
        print(db.get("seven"))
    except RuntimeError as x:
        print(x)
    print()


def main():
    """
    Main test driver that demonstrates the proxy pattern implementation.
    Tests Database, SecureDB, and CacheDB both individually and in combination.
    """
    # Hard code this exact name
    db = Database("db.dat")
    test(db)
    
    # Hard code this exact name
    userdb = Database("userdb.dat")
    sdb = SecureDB(db, userdb)
    test(sdb)
    
    cdb = CacheDB(sdb)
    test(cdb)
    
    print("Cache contents: " + cdb.inspect())
    
    try:
        db2 = Database("noname.dat")
    except RuntimeError as x:
        print(x)


if __name__ == "__main__":
    main()


