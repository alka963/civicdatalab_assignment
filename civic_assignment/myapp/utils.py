import hmac
import hashlib

SECRET = "test_secret"

def verify_signature(body, signature):
    expected = hmac.new(
        SECRET.encode(),
        body,
        hashlib.sha256
    ).hexdigest()

    return hmac.compare_digest(expected, signature)