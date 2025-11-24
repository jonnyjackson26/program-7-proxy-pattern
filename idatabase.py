from abc import ABC, abstractmethod


class IDatabase(ABC):
    # simple interface for database ops
    @abstractmethod
    def getID(self):
        # return the database id (usually the filename)
        pass

    @abstractmethod
    def exists(self, key):
        # return True if key is in the db, False otherwise
        pass

    @abstractmethod
    def get(self, key):
        # return the value for key or raise RuntimeError if missing
        pass


