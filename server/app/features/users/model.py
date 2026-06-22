from sqlalchemy import  String, Boolean, DateTime,func
from datetime import date
from sqlalchemy.orm import Mapped,mapped_column
from datetime import datetime
from app.core.database import Base
from shared.utils import generate_uuid
# id,email,hashed_password,is_active,is_admin,created_at
class User(Base):
    __tablename__ = "users"
    id:Mapped[str] = mapped_column(String,primary_key=True,default = generate_uuid())
    email:Mapped[str] = mapped_column(String,unique=True,nullable=False)
    hashed_password:Mapped[str] = mapped_column(String,nullable=False)
    is_active:Mapped[bool] = mapped_column(Boolean,default=False)
    is_admin:Mapped[bool] = mapped_column(Boolean,default=False)
    created_at:Mapped[datetime] = mapped_column(DateTime,default=func.now())
    updated_at:Mapped[datetime] = mapped_column(DateTime,default=func.now(),onupdate=func.now())