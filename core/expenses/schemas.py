from pydantic import BaseModel,Field
from typing import Optional
from decimal import Decimal
from datetime import datetime

class ExpensBase(BaseModel):
    amount:Decimal = Field(...,description="Expens amount")
    category_id: int = Field(..., description="آی‌دی دسته‌بندی (مثلاً: خوراکی)")
    description: Optional[str] = Field(None,min_length=3,max_length=150,description="Expens description")
     

class CreatedExpens(ExpensBase):
    pass

class UpdateExpens(BaseModel):
    amount: Optional[Decimal] = None
    category_id: Optional[int] = None
    description: Optional[str] = Field(None, min_length=3, max_length=150)

class ResponseExpens(ExpensBase):
    id:int = Field(...,description="id Expens")

    created_at: datetime = Field(..., alias="createt_data") 
    updated_at: datetime = Field(..., alias="update_data")


    class Config:
        from_attributes = True