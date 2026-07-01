from sqlalchemy import Column,String,Integer,Boolean,DateTime,func,ForeignKey,DECIMAL,Text
from sqlalchemy.orm import relationship
from core.database import Base



class ExpenseModel(Base):
    __tablename__ = "expense"

    id = Column(Integer,primary_key=True,autoincrement=True)
    user_id = Column(Integer,ForeignKey("users.id"))
    category_id = Column(Integer,ForeignKey("categorys.id"))
    amount = Column(DECIMAL,nullable=False)
    description = Column(Text(150),nullable=True)

    createt_data = Column(DateTime,server_default=func.now())
    update_data = Column(DateTime,server_default=func.now(),server_onupdate=func.now())

    user = relationship("UserModel",back_populates="expens")
    categor = relationship("Category",back_populates="expens")
