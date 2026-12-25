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



# ==============================================================================
# 2. INITIALIZATION-SAFE SINGLETON (Single-Threaded)
# ==============================================================================
# Problem Solved:
#   - Prevents `__init__` from running multiple times on the same instance.
#   - Stops subsequent calls from overwriting initial attributes/state.
#
# How It Works:
#   - Sets `_initialized = False` inside `__new__` when the object is first created.
#   - Checks `if self._initialized:` at the start of `__init__` to skip re-setup.
#
# Remaining Limitation:
#   - Still NOT thread-safe (race condition possible if multiple threads call
#     the constructor at the exact same time).
# ==============================================================================


 """
    Initialization-safe Singleton implementation (single-threaded).

    Purpose:
        Guarantees that `__init__` runs only once when the instance is first
        created, preventing repeated setup logic or accidental overwriting of
        attributes on subsequent calls.

    Mechanism:
        - Attaches an `_initialized = False` flag to the new instance inside `__new__`.
        - Checks `if self._initialized:` at the entry of `__init__` to return early.

    Trade-offs:
        - Safe for single-threaded applications where state must remain intact.
        - Not thread-safe: concurrent threads can still cause a race condition
          during initial instantiation.
    """

 class Database:
     _instance = None

     def __new__(cls):
         if cls._instance is None:
             cls._instance = super().__new__(cls)
             cls._instance._initialized = False
         return cls._instance

     def __init__(self):
         if self._initialized:
             return
         self._initialized = True


"""
   Thread-safe implementation of the Singleton design pattern.

   Ensures that only one instance of the class is created,
   even when multiple threads attempt to instantiate it
   simultaneously.

   A threading lock prevents race conditions during instance
   creation. All subsequent instantiation requests return
   the existing instance.
   """
import threading

class Database:

    _instance = None
    _lock = threading.Lock()

    def __new__(cls):
        with cls._lock:
            if cls._instance is None:
                cls._instance = super().__new__(cls)
                cls._instance._initialized = False
            return cls._instance



 """
    Thread-safe Singleton implementation using Double-Checked Locking.

    Ensures that only one instance of the Database class is created,
    even when multiple threads attempt to create an instance
    simultaneously.

    The first check avoids unnecessary lock acquisition when an
    instance already exists, improving performance.

    The second check, performed inside the lock, prevents multiple
    threads from creating separate instances while waiting for
    the lock.

    This implementation supports lazy instantiation, meaning the
    instance is created only when it is first requested.

    Note:
        Thread safety applies to instance creation. Additional
        initialization logic and shared mutable data may require
        separate synchronization.
    """


import threading

class Database:
    _instance = None
    _lock = threading.Lock()

    def __new__(cls):
        if cls._instance is None:
            with cls._lock:
                if cls._instance is None:
                    cls._instance = super().__new__(cls)
        return cls._instance


