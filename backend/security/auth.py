import secrets
import hashlib
import hmac


def generate_token():
    """Generate a secure random authentication token."""
    return secrets.token_urlsafe(32)


def hash_token(token):
    """Create a SHA-256 hash of the token."""
    return hashlib.sha256(token.encode()).hexdigest()


def verify_token(token, stored_hash):
    """Verify a token against its stored hash."""
    token_hash = hash_token(token)

    return hmac.compare_digest(token_hash, stored_hash)