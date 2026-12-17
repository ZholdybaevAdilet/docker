import bcrypt


password = "Adilet 2011"

hashed = bcrypt.hashpw(password.encode(), bcrypt.gensalt())


print(password)
print(hashed)


def check_password(plain_password: str, hashed_password: bytes) -> bool:
    return bcrypt.checkpw(plain_password.encode(), hashed_password)


print("Правильный пароль:", check_password("Adilet 2011", hashed))    # True
print("Неправильный пароль:", check_password("qwerty2012", hashed))   # False