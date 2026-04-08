from passlib.context import CryptContext

#command to create a hash for password
pwd_context=CryptContext(schemes=["bcrypt"], deprecated="auto")

def hash(password: str):
    return pwd_context.hash(password)

def verify1(palin_Pass, hash_pass):
    return pwd_context.verify(palin_Pass, hash_pass)