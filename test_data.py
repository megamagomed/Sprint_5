import random
import uuid

class Urls:
    MAIN_PAGE = "https://qa-desk.stand.praktikum-services.ru"
    LOGIN_PAGE = f"{MAIN_PAGE}/login"
    REGISTRATION_PAGE = f"{MAIN_PAGE}/regiatration"
    PROFILE_PAGE = f"{MAIN_PAGE}/profile"


class TestData:
    password = "12345a!"
    profile_name_text = "User."
    product_name = "Картошка квадратная"
    category = "Садоводство"
    city = "Москва"
    condition = "Б/У"