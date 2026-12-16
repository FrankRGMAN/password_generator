import random
import string


def generate_password(length=12):
    if length < 4:
        raise ValueError("La longitud mínima es 4 caracteres")

    lowercase = random.choice(string.ascii_lowercase)
    uppercase = random.choice(string.ascii_uppercase)
    number = random.choice(string.digits)
    symbol = random.choice(string.punctuation)

    remaining = [
        random.choice(
            string.ascii_letters
            + string.digits
            + string.punctuation
        )
        for _ in range(length - 4)
    ]

    password_list = [
        lowercase,
        uppercase,
        number,
        symbol,
        *remaining
    ]

    random.shuffle(password_list)

    return "".join(password_list)


def has_uppercase(password):
    return any(c.isupper() for c in password)


def has_number(password):
    return any(c.isdigit() for c in password)


def has_symbol(password):
    return any(c in string.punctuation for c in password)
