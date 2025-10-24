class A:
    """
    Example of a Singleton implementation using a class method.

    This class enforces that only one instance of itself can exist.
    Attempting to initialize it directly with the constructor will raise an error.
    Instead, use the `get_instance()` method to access the single shared instance.

    Example
    -------
    >>> a1 = A.get_instance()
    >>> a2 = A.get_instance()
    >>> a1 is a2
    True

    Attributes
    ----------
    _instance : A or None
        Holds the single instance of the class. Initialized as None.

    Methods
    -------
    get_instance()
        Returns the single shared instance of the class. Creates it if it doesn't exist.
    """

    _instance = None

    def __init__(self):
        raise RuntimeError("Call get_instance() instead")

    @classmethod
    def get_instance(cls):
        if cls._instance is None:
            cls._instance = cls.__new__(cls)
        return cls._instance

class Singleton(type):
    """
    A metaclass-based Singleton implementation.

    This metaclass ensures that any class using it will only ever have one instance.
    When a class uses `Singleton` as its metaclass, attempts to create new instances
    will always return the same object.

    Example
    -------
    >>> class B(metaclass=Singleton):
    ...     pass
    >>> b1 = B()
    >>> b2 = B()
    >>> b1 is b2
    True

    Attributes
    ----------
    _instance : object or None
        Stores the single instance of the class that uses this metaclass.

    Methods
    -------
    __call__(*args, **kwargs)
        Intercepts instance creation and ensures only one instance exists.
    """

    _instance = None

    def __call__(self, *args, **kwargs):
        if self._instance is None:
            self._instance = super().__call__(*args, **kwargs)
        return self._instance
    
    
class B(metaclass=Singleton):
    """
    Example class that uses the Singleton metaclass.

    This class automatically becomes a Singleton through its metaclass,
    meaning every time you create an object from it, you get the same instance.

    Example
    -------
    >>> b1 = B()
    >>> b2 = B()
    >>> b1 is b2
    True
    """
    pass
