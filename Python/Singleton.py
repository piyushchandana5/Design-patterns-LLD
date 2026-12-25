"""
Singleton Pattern (Basic / Single-Threaded Baseline)

Purpose:
    Ensures a class has only one instance in memory and provides a global
    point of access to it by overriding __new__.

Interview Context & Trade-offs:
    - Good initial baseline to write quickly in an LLD interview.
    - Not thread-safe: concurrent threads can create multiple instances.
    - Not initialization-safe: __init__ executes every time Database() is called.
    - Next optimizations: Add a threading.Lock() (double-checked locking)
      and an _initialized flag to prevent repeated setup.
"""

class Database:
    _instance = None

    def __new__(cls):
        if cls._instance is None:
            cls._instance = super().__new__(cls)
        return cls._instance

    def __init__(self):
        print("Database created")


