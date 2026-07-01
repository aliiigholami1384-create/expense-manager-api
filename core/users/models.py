from sqlalchemy import Column,String,Integer,Boolean,DateTime,func,ForeignKey
from sqlalchemy.orm import relationship
from passlib.context import CryptContext
from core.database import Base

password_hash_log = CryptContext(schemes=["bcrypt"],deprecated = "auto")

class UserModel(Base):
    __tablename__ = "users"

    id = Column(Integer,primary_key=True,autoincrement=True)
    username = Column(String(150),nullable=False)
    password = Column(String,nullable=False,unique=True)
    is_activ = Column(Boolean,default=True)

    create_data = Column(DateTime,server_default=func.now())
    updata_data = Column(DateTime,server_default=func.now(),server_onupdate=func.now())
    tokenses = relationship("Token",back_populates="userses")

    categories = relationship("Category",back_populates="user")
    expens = relationship("ExpenseModel",back_populates="user")

    def hash_password(self,plain_password:str)->str:
        return password_hash_log.hash(plain_password)

    def hash_check(self,plain_password_chek:str)->bool:
        return password_hash_log.verify(plain_password_chek,self.password)
    
    def hash_log(self,plain_password_log:str)->None:
        self.password = self.hash_password(plain_password_log)

class Token(Base):
    __tablename__ = "tokens"

    id = Column(Integer,primary_key=True,autoincrement=True)
    user_id = Column(Integer,ForeignKey("users.id"))
    token = Column(String,nullable=False,unique=True)
    create_data = Column(DateTime,server_default=func.now())

    userses = relationship("UserModel",back_populates="tokenses",uselist=False)