import secrets
import time

from . import config
from .log import event


class ShareError(ValueError):
    pass


def create_share(shares, owner, file_id, days=7, password=None, ip=None, agent=None):
    """Create a link that anyone can open until it expires."""
    if not 1 <= days <= config.SHARE_MAX_DAYS:
        raise ShareError(f"Die Gültigkeit muss zwischen 1 und {config.SHARE_MAX_DAYS} Tagen liegen.")
    if password is not None and len(password) < 8:
        raise ShareError("Das Kennwort braucht mindestens 8 Zeichen.")
    token = secrets.token_urlsafe(24)
    shares[token] = {"file": file_id, "owner": owner, "expires": time.time() + days * 86400, "password": password}
    event("share_created", "success", user=owner, ip=ip, agent=agent, file=file_id, days=days, protected=password is not None)
    return f"/s/{token}"


def revoke_share(shares, owner, token):
    """Only the owner can revoke. The link stops working at once."""
    if token not in shares or shares[token]["owner"] != owner:
        raise ShareError("Diesen Link gibt es nicht.")
    del shares[token]
    event("share_revoked", "success", user=owner)
