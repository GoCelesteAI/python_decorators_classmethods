# Mini Project: User System with Decorators

from functools import wraps
from datetime import datetime


# Auth decorator
def require_auth(func):
    @wraps(func)
    def wrapper(user, *args, **kwargs):
        if not user.is_logged_in:
            print(f"  Access denied: {user.username} not logged in")
            return None
        return func(user, *args, **kwargs)
    return wrapper


# Role decorator
def require_role(role):
    def decorator(func):
        @wraps(func)
        def wrapper(user, *args, **kwargs):
            if role not in user.roles:
                print(f"  {user.username} lacks '{role}' role")
                return None
            return func(user, *args, **kwargs)
        return wrapper
    return decorator


# User class
class User:
    _all_users = []

    def __init__(self, username, roles=None):
        self.username = username
        self.roles = roles or []
        self.is_logged_in = False
        self._login_time = None
        User._all_users.append(self)

    @classmethod
    def from_dict(cls, data):
        return cls(data["username"], data.get("roles", []))

    @classmethod
    def get_all_users(cls):
        return cls._all_users

    @staticmethod
    def validate_username(name):
        return len(name) >= 3 and name.isalnum()

    @property
    def session_duration(self):
        if not self._login_time:
            return "Not logged in"
        delta = datetime.now() - self._login_time
        return f"{delta.seconds}s"

    def login(self):
        self.is_logged_in = True
        self._login_time = datetime.now()
        print(f"  {self.username} logged in")

    def logout(self):
        self.is_logged_in = False
        self._login_time = None
        print(f"  {self.username} logged out")


# Protected actions
@require_auth
def view_profile(user):
    print(f"  Profile: {user.username}, roles: {user.roles}")

@require_auth
@require_role("admin")
def delete_user(user, target):
    print(f"  {user.username} deleted {target}")


# Demo
print("=== User System ===")
admin = User("admin01", ["admin", "user"])
guest = User.from_dict({"username": "guest42"})

print(f"  Valid 'admin01': {User.validate_username('admin01')}")
print(f"  Valid 'ab': {User.validate_username('ab')}")
print(f"  Total users: {len(User.get_all_users())}")

print()
print("=== Auth Required ===")
view_profile(guest)
guest.login()
view_profile(guest)

print()
print("=== Role Required ===")
admin.login()
delete_user(guest, "old_user")
delete_user(admin, "old_user")

print()
print("=== Session Info ===")
print(f"  Admin session: {admin.session_duration}")
admin.logout()
