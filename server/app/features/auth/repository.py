from sqlalchemy.orm import Session
from features.users.model import User

class AuthRepository:
    def __init__(self,db:Session):
        self.db