import sqlite3

_connexion = None

def get_connexion(bd="voyage"):
    global _connexion
    if _connexion is None:
        _connexion = sqlite3.connect(f"Databases/{bd}.db", check_same_thread=False)
        _connexion.execute("PRAGMA foreign_keys = ON")
        _connexion.execute("PRAGMA journal_mode=WAL")  # ← bonus : moins de locks
    return _connexion

