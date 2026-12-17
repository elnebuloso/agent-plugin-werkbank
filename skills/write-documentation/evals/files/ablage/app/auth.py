import hashlib
import hmac
import time

from . import config
from .log import event

_failures = {}  # user -> (count, locked_until)


class Locked(Exception):
    pass


def login(users, name, password, ip, agent):
    """Return True on success. Five failures in a row lock the account for 15 minutes."""
    count, until = _failures.get(name, (0, 0))
    if until > time.time():
        event("login", "denied", user=name, ip=ip, agent=agent, level="warn", reason="locked")
        raise Locked(name)
    stored = users.get(name)
    ok = stored is not None and hmac.compare_digest(
        stored["hash"], hashlib.scrypt(password.encode(), salt=stored["salt"], n=2**14, r=8, p=1)
    )
    if ok:
        _failures.pop(name, None)
        event("login", "success", user=name, ip=ip, agent=agent)
        return True
    count += 1
    reason = "unknown_user" if stored is None else "bad_password"
    locked = count >= config.LOCK_AFTER
    _failures[name] = (0 if locked else count, time.time() + config.LOCK_MINUTES * 60 if locked else 0)
    event("login", "failure", user=name, ip=ip, agent=agent, level="warn", reason=reason)
    return False
