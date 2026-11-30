"""Provision a Studio administrator from protected deployment variables."""
import os
import sqlalchemy as sa
from . import auth, db

def bootstrap():
    email = os.environ.get("CHANGLONG_ADMIN_EMAIL", "").strip().lower()
    password = os.environ.get("CHANGLONG_ADMIN_PASSWORD", "")
    if not email and not password:
        return
    if not email or not password or len(password) < 12:
        raise RuntimeError("Set both Studio administrator variables; password must be at least 12 characters.")
    with db.engine.connect() as conn:
        existing = conn.execute(sa.select(db.users).where(db.users.c.email == email)).first()
    if existing:
        if not existing.is_admin:
            raise RuntimeError("Configured administrator email already belongs to a non-admin account.")
        return
    user, _ = auth.signup(email, password, "Studio Administrator")
    auth.mark_verified(user.id)
    with db.engine.begin() as conn:
        conn.execute(db.users.update().where(db.users.c.id == user.id).values(is_admin=True))
