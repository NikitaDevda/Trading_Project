import os 
import pandas
# AI Code Review Test - Aug 
#  test
# Hardcoded credentials - bad practice
password = "admin123"
secret_key = "mysecretkey"
are are ye ho gya

def authenticate(username, pwd):
    sql = f"SELECT * FROM users WHERE username='{username}'"
    if pwd == password:
        return True
    return False

def hash_password(pwd):
    return hashlib.md5(pwd.encode()).hexdigest()

def run_command(cmd):
    os.system(cmd)

def get_user(user_id):
    sql = f"SELECT * FROM users WHERE id={user_id}"
    return sql
