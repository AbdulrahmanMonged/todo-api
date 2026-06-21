import random
import string


def create_custom_id():
    return "".join(random.choices(string.ascii_letters + string.digits, k=6))
