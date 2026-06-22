from sqlalchemy.orm import Session
from users.model import User


class UserRepository:
    def __init__(self, db: Session):
        self.db = db

    # -------------------------
    # READ OPERATIONS
    # -------------------------

    def get_by_id(self, user_id: str):
        return self.db.get(User,user_id)

    def get_by_email(self, email: str):
        return self.db.query(User).filter(User.email == email).first()

    def get_all(self, limit: int = 100):
        return self.db.query(User).limit(limit).all()
    
    def get_all_admin(self,limit:int=100):
        return self.db.query(User).filter(User.is_admin ==True).limit(limit).all()
    def get_all_active_user(self,limit:int=100):
        return self.db.query(User).filter(User.is_active ==True).limit(limit).all()
    # -------------------------
    # CREATE OPERATION
    # -------------------------

    def create_user(self, email: str, hashed_password: str):
        user = User(
            email=email,
            hashed_password=hashed_password
        )

        self.db.add(user)
        self.db.commit()
        self.db.refresh(user)

        return user
    
    # -------------------------
    # UPDATE OPERATION
    # -------------------------
    
    def update_user(self, user_id: str, **kwargs):
        user = self.get_by_id(user_id)
        if not user:
            return None
        
        for key, value in kwargs.items():
            if hasattr(user, key) and value is not None:
                setattr(user, key, value)
        
        self.db.commit()
        self.db.refresh(user)
        return user   
      
      
      
      

    # -------------------------
    # DELETE OPERATION
    # -------------------------
    
    def delete_user(self, user_id: str):
        user = self.get_by_id(user_id)

        if not user:
            return None

        self.db.delete(user)
        self.db.commit()

        return user