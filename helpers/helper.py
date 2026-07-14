import uuid

def generate_user():
    return {
        "email": f"{uuid.uuid4().hex[:10]}@mail.ru",
        "password": uuid.uuid4().hex[:10],
        "name": uuid.uuid4().hex[:8]
    }
