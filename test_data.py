import uuid
import random

URL = "https://qa-desk.stand.praktikum-services.ru/"

existing_user_email =""
def valid_user_email():
    valid_user_email = f"test_email{uuid.uuid4()}@yandex.ru"
    existing_user_email = valid_user_email
    return valid_user_email
invalid_user_email = f"test_email{random.randint(1,1000)}"
existing_user_email = f"test_email{uuid.uuid4()}@yandex.ru"
PASSWORD = "12345a!"
profile_name_text = "User."
product_name = "Картошка квадратная"
category = "Садоводство"
city = "Москва"
condition = "Б/У"