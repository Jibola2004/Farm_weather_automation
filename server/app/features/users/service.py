from app.core.security import hash_password
from app.shared.exceptions import BadRequestException
from users.repository import UserRepository
from users.schemas import UserCreate,UserUpdate
from sqlalchemy.orm import Session

class UserService:
    def __init__(self, db: Session):
        self.repo = UserRepository(db)

    def create_user(self, data: UserCreate):
        if self.repo.get_by_email(data.email):
            raise BadRequestException("User already exists")

        return self.repo.create_user(
            email=data.email,
            hashed_password=hash_password(data.password)
        )
    def get_user_by_id(self,user_id:str):
        user = self.repo.get_by_id(user_id)

        if not user:
            raise BadRequestException(
                "User with given ID does not exist"
            )

        return user
    def get_user_by_email(self,email:str):
        user =self.repo.get_by_email(email)
        if not user:
            raise BadRequestException(
                "User not found"
            )

        return user
        
    
    def get_users(self,limit:int):
        return self.repo.get_all(limit)
    def get_active_users(self,limit:int):
        return self.repo.get_all_active_user(limit)
    def get_admin_users(self,limit:int):
        return self.repo.get_all_admin(limit)        
        
        
        
            
    
    
    def update_user(self, user_id: str, data: UserUpdate):
        # Check if user exists
        existing_user = self.repo.get_by_id(user_id)
        if not existing_user:
            raise BadRequestException("User with given ID does not exist")
        
        # Check email uniqueness if updating email
        if (
    data.email is not None
    and data.email != existing_user.email
):
            if self.repo.get_by_email(data.email):
                raise BadRequestException("Email already exists")
        
        # Prepare update data
        update_data = {}
        
        # Handle email
        if data.email is not None:
            update_data['email'] = data.email
            
        # Handle password
        if data.password is not None:
            update_data['hashed_password'] = hash_password(data.password)
        
        # Handle is_active - IMPORTANT: explicitly check for None
        if data.is_active is not None:
            update_data['is_active'] = data.is_active
        
        # Handle is_admin - IMPORTANT: explicitly check for None
        if data.is_admin is not None:
            update_data['is_admin'] = data.is_admin
        
        # Only update if there's something to update
        if not update_data:
            return existing_user
        
        return self.repo.update_user(user_id, **update_data)    
        
    def delete_user(self,user_id:str):
        user = self.repo.get_by_id(user_id)

        if not user:
            raise BadRequestException(
                "User with given ID does not exist"
            )
        
        
        return self.repo.delete_user(user_id)
                
        
            
             
        