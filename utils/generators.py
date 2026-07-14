import random
import string


def generate_login(cohort_number: int = 5, first_name: str = "test", last_name: str = "testov") -> str:

    random_digits = "".join(random.choices(string.digits, k=3))
    return f"{first_name}_{last_name}_{cohort_number}_{random_digits}@yandex.ru"


def generate_password(length: int = 8) -> str:
    
    if length < 6:
        raise ValueError("Пароль должен быть не короче 6 символов")
    chars = string.ascii_letters + string.digits
    return "".join(random.choices(chars, k=length))


def generate_invalid_password() -> str:
  
    return "".join(random.choices(string.digits, k=3))


def generate_name() -> str:
    return "TestUser" + "".join(random.choices(string.digits, k=3))
