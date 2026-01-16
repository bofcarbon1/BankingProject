# We are going with a popular banking authentication
# At least user and password and probably JWT

# Suggested ideas
# long passwords with patterns that are more challenging to break
# Multi factor authentication like openID connect, SAML, kerboros
# for mobile requests add a security code. Ah were does that code
# get checked? Here in our security service? The code is generated
# and sent to the mobile app. So my guess would be after level 1,2
# security checks. Then get code from mobile and if match authenticated
#

from passlib.context import CryptContext
from fastapi.security import HTTPBasicCredentials
from fastapi.security import HTTPBasic

from secrets import compare_digest
from models.data.bank import BankAccount

crypt_context = CryptContext(schemes=["sha256_crypt", "md5_crypt"])

http_basic = HTTPBasic()


def get_password_hash(password):
    return crypt_context.hash(password)


def verify_password(plain_password, hashed_password):
    return crypt_context.verify(plain_password, hashed_password)


def authenticate(credentials: HTTPBasicCredentials, account: BankAccount):
    try:
        is_username = compare_digest(credentials.username, account.user)
        is_password = compare_digest(credentials.password, account.password)
        verified_password = verify_password(credentials.password, get_password_hash(account.password))
        return (verified_password and is_username and is_password)
    except Exception as e:
        print(e)
        return False

