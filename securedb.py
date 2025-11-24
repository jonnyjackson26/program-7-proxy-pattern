from idatabase import IDatabase


class SecureDB(IDatabase):
    # proxy that asks for login before forwarding calls
    def __init__(self, database, user_database):
        # wrapped db and a userdb (username -> password)
        self._database = database
        self._user_database = user_database
        self._authenticated = False

    def getID(self):
        # return wrapped db id
        return self._database.getID()

    def _authenticate(self):
        # prompt for username/password and check userdb
        username = input("Enter username: ")
        password = input("Enter password: ")
        if not self._user_database.exists(username):
            raise RuntimeError("Authentication failed")
        stored_password = self._user_database.get(username)
        if stored_password != password:
            raise RuntimeError("Authentication failed")
        self._authenticated = True

    def _ensure_authenticated(self):
        # do lazy auth on first access
        if not self._authenticated:
            self._authenticate()

    def exists(self, key):
        # secure exists: force auth then forward
        self._ensure_authenticated()
        return self._database.exists(key)

    def get(self, key):
        # secure get: force auth then forward
        self._ensure_authenticated()
        return self._database.get(key)


