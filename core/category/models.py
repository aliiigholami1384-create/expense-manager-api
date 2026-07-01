from sqlalchemy import Column,String,Integer,Boolean,DateTime,func,ForeignKey,DECIMAL,Text
from sqlalchemy.orm import relationship
from core.database import Base


class Category(Base):
    __tablename__ = "categorys"

    id = Column(Integer,primary_key=True,autoincrement=True)
    name = Column(String,nullable=False)
    user_id = Column(Integer,ForeignKey("users.id"),nullable=True)

    user = relationship("UserModel",back_populates="categories")
    expens = relationship("ExpenseModel",back_populates="categor")
