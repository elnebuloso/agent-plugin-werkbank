# Sessions and login

A session lasts 30 minutes. We chose server-side sessions because a token could not be
revoked when someone leaves the company, and because the app runs as a single instance
anyway, so there is no shared store to operate. The price is that a restart logs everyone out.

| Setting | Default |
|---|---|
| `ABLAGE_SESSION_MINUTES` | 30 |

After five failed logins in a row the account is locked for 15 minutes.

To change the session length:

1. Set `ABLAGE_SESSION_MINUTES` in `deploy/compose.yaml`.
2. Run `docker compose up -d`.

Locking by account rather than by address was a trade-off: offices share one address, so
an address lock would hit everyone. The downside is that an attacker can lock out a known user.
