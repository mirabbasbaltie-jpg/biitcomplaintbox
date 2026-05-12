import hashlib

def image_hash(data: bytes | None) -> str | None:
    return hashlib.sha256(data).hexdigest() if data else None
