import uuid
import random

class EmailGenerator:
    def valid_user_email():
        valid_user_email = f"test_email{uuid.uuid4()}@yandex.ru"
        return valid_user_email
    
    def invalid_user_email():
        invalid_user_email = f"test_email{random.randint(1,1000)}"
        return invalid_user_email