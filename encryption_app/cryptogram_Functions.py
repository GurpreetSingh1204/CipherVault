import hashlib

def SHA256(text):
    return hashlib.sha256(text.encode()).hexdigest()

def MD5(text):
    return hashlib.md5(text.encode()).hexdigest()

def SHA1(text):
    return hashlib.sha1(text.encode()).hexdigest()

def Blake2s(text):
    return hashlib.blake2s(text.encode()).hexdigest()
