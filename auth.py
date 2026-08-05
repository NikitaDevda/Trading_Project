import os
import hashlib

# Hardcoded credentials
password = "admin123"
api_key = "sk-secret-key-123"

def login(user, pwd):
    sql = f"SELECT * FROM users WHERE name='{user}'"
    if pwd == password:
        os.system(f"echo {user} logged in")
        return True

def hash_pwd(p):
    return hashlib.md5(p.encode()).hexdigest()

def run(cmd):
    eval(cmd)
