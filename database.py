from idatabase import IDatabase


class Database(IDatabase):
    # db that reads key/value pairs from a file and keeps it open
    def __init__(self, filename):
        # try to open the file, raise if not found
        self._filename = filename
        try:
            self._file = open(filename, 'r')
        except FileNotFoundError:
            raise RuntimeError(f"{filename} does not exist")

    def getID(self):
        # return the filename used for this db
        return self._filename

    def exists(self, key):
        # check file for key (always read from file)
        self._file.seek(0)
        for line in self._file:
            line = line.strip()
            if not line:
                continue
            parts = line.split(' ', 1)
            if len(parts) >= 1 and parts[0] == key:
                return True
        return False

    def get(self, key):
        # get value for key from file or raise if not found
        self._file.seek(0)
        for line in self._file:
            line = line.strip()
            if not line:
                continue
            parts = line.split(' ', 1)
            if len(parts) >= 1 and parts[0] == key:
                if len(parts) == 2:
                    return parts[1]
                else:
                    return ""
        raise RuntimeError(f"No such record: {key}")

    def __del__(self):
        # close file when object is destroyed
        if hasattr(self, '_file') and self._file:
            self._file.close()


