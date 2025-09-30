import random
import string

class DataGenerator:
    @staticmethod
    def generate_email():
        username = ''.join(random.choices(string.ascii_lowercase, k=10))
        return f"{username}@example.com"
    
    @staticmethod
    def generate_password():
        return ''.join(random.choices(string.ascii_letters + string.digits, k=10))
    
    @staticmethod
    def generate_name():
        return f"User{random.randint(1000, 9999)}"