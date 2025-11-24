# Proxy Pattern Jorgensen CS 3450


db.dat contains the main database entries:
userdb.dat contains username/password pairs for authentication:


## Example run
```
python3 database_test.py
the first value
the second value
True
the third value
the fourth value
the fourth value
the fifth value
the sixth value
the first value
No such record: seven

Enter username: ryan
Enter password: anything
Authentication failed

Enter username: chuck
Enter password: foo
the first value
the second value
found key "two" in cache
True
the third value
the fourth value
found key "four" in cache
the fourth value
the fifth value
the sixth value
the first value
No such record: seven

Cache contents: [one], [six], [five], [four], [three], 
noname.dat does not exist

```