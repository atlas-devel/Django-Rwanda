from functools import wraps
from datetime import datetime


# 🔹 Logging decorator
def track_access(func):
    """
    Logs the method call with name, arguments, and timestamp.
    """

    @wraps(func)
    def wrapper(*args, **kwargs):
        timestamp = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
        print(
            f"[{timestamp}] Called {func.__name__} with args={args[1:]}, kwargs={kwargs}"
        )
        return func(*args, **kwargs)

    return wrapper


# 🔹 Permission control closure
def permission_check(required_role):
    """
    Only allows users with the required_role to run the decorated method.
    """

    def decorator(func):
        @wraps(func)
        def wrapper(self, user, *args, **kwargs):
            if user.role != required_role:
                raise PermissionError(
                    f"{user.name} is not allowed to perform this action!"
                )
            return func(self, user, *args, **kwargs)

        return wrapper

    return decorator
