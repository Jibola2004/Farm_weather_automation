import uuid

def generate_uuid():
    return str(uuid.uuid4)


def slugify(text:str):
    return text.lower().replace(" ","-")


