from database import Database
from cachedb import CacheDB
from securedb import SecureDB


def test(db):
    # simple sequence of gets/exists used to exercise the db
    try:
        print(db.get("one"))
        print(db.get("two"))
        print(db.exists("two"))  # call to exists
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
    # main driver: test raw db, secure proxy, then cache proxy
    db = Database("db.dat")
    test(db)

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


