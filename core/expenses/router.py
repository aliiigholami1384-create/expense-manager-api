from fastapi import APIRouter,Depends,HTTPException,Query,status
from sqlalchemy import func
from fastapi.responses import JSONResponse
from sqlalchemy.orm import Session
from core.database import get_db
from expenses.schemas import *
from expenses.models import ExpenseModel
from typing import List
from auth.jtoken import user_token_all
from category.models import Category


router = APIRouter(tags=["expense"],prefix="/expense")

@router.get("/expense_all",response_model=List[ResponseExpens])
async def expense_all(db:Session=Depends(get_db),user=Depends(user_token_all),
        category_id: Optional[int] = Query(None, description="فیلتر بر اساس آی‌دی دسته‌بندی"),
        limit:int = Query(10,gt=0,le=50,description="limiting the number of item to retrive"),
        offset:int = Query(0,ge=0,description="use for paginating based on passed item")):
            
            
        query= db.query(ExpenseModel).filter(ExpenseModel.user_id == user.id)
        if category_id:
                query = query.filter(ExpenseModel.category_id == category_id)
        
        expenses = query.limit(limit).offset(offset).all()
        return expenses
    
        

@router.get("/expense_id/{get_id}",response_model=ResponseExpens)
async def expense_id(get_id:int,db:Session=Depends(get_db),user=Depends(user_token_all)):
        expense_obj = db.query(ExpenseModel).filter(ExpenseModel.id == get_id,ExpenseModel.user_id == user.id).first()
        if not expense_obj:
                raise HTTPException(status_code=status.HTTP_404_NOT_FOUND,detail="هزینه مورد نظر یافت نشد")
        return expense_obj

@router.post("/expense_created",response_model=ResponseExpens)
async def expense_created(request:CreatedExpens,db:Session=Depends(get_db),user=Depends(user_token_all)):
        category_check = db.query(Category).filter(Category.id == request.category_id, Category.user_id == user.id).first()
        if not category_check:
                raise HTTPException(status_code=status.HTTP_400_BAD_REQUEST, detail="دسته‌بندی انتخاب شده نامعتبر است یا متعلق به شما نیست")
        exp_data = request.model_dump()
        exp_data.update({"user_id": user.id})
        expense_obj = ExpenseModel(**exp_data)
        db.add(expense_obj)
        db.commit()
        db.refresh(expense_obj)
        return expense_obj      


@router.put("/expense_update/{get_id}",response_model=ResponseExpens)
async def expense_created(get_id:int,request:UpdateExpens,db:Session=Depends(get_db),user=Depends(user_token_all)):
        expense_obj = db.query(ExpenseModel).filter(ExpenseModel.id == get_id,ExpenseModel.user_id == user.id).first()
        if not expense_obj:
                raise HTTPException(status_code=status.HTTP_404_NOT_FOUND,detail="id not found")
        if request.category_id:
                category_check = db.query(Category).filter(Category.id == request.category_id, Category.user_id == user.id).first()
        if not category_check:
                raise HTTPException(status_code=status.HTTP_400_BAD_REQUEST, detail="دسته‌بندی جدید نامعتبر است")
        for key,value in request.model_dump(exclude_unset=True).items():
                setattr(expense_obj,key,value)
        db.commit()
        db.refresh(expense_obj)
        return expense_obj

@router.delete("/delete_expense/{get_id}")
async def delete_expense(get_id,db:Session=Depends(get_db),user=Depends(user_token_all)):
        expense_obj = db.query(ExpenseModel).filter(ExpenseModel.id == get_id,ExpenseModel.user_id == user.id).first()
        if not expense_obj:
                raise HTTPException(status_code=status.HTTP_404_NOT_FOUND,detail="هزینه یافت نشد")
        db.delete(expense_obj)
        db.commit()
        return JSONResponse(content={"message": "با موفقیت حذف شد"})
        
    



@router.get("/total")
async def get_total_expenses(db: Session = Depends(get_db), user = Depends(user_token_all)):
        total_amount = db.query(func.sum(ExpenseModel.amount)).filter(ExpenseModel.user_id == user.id).scalar()
        return JSONResponse(content={"total_amount": float(total_amount or 0)})
