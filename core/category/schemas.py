from pydantic import BaseModel,Field
from typing import Optional
from decimal import Decimal
from datetime import datetime

class CategoryBase(BaseModel):
    name: str = Field(..., min_length=2, max_length=50, description="نام دسته‌بندی (مثلاً: خوراکی)")

class CategoryResponse(BaseModel):
    id: int
    name: str
    user_id: Optional[int] = None
    class Config:
        from_attributes = True