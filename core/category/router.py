from fastapi import APIRouter,Depends,HTTPException,Query,status
from fastapi.responses import JSONResponse
from sqlalchemy.orm import Session
from core.database import get_db
from category.schemas import *
from category.models import Category
from typing import List
from auth.jtoken import user_token_all
from core.i18n import get_language, _


router = APIRouter(tags=["cetegorie"],prefix="/cetegorie")

@router.post("/categorie_created",response_model=CategoryResponse)
async def categorie_created(request:CategoryBase,db:Session=Depends(get_db),
                            user = Depends(user_token_all),
                            lang: str = Depends(get_language)):
    categort_obj = Category(**request.model_dump(),user_id = user.id)
    db.add(categort_obj)
    db.commit()
    db.refresh(categort_obj)
    return categort_obj


@router.get("/category_all",response_model=List[CategoryResponse])
async def category_all(db:Session=Depends(get_db),
                       user = Depends(user_token_all),
                       lang: str = Depends(get_language)):
    categort_obj = db.query(Category).filter(Category.user_id == user.id).all()
    if not categort_obj:
                raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail=_("category_list_empty", lang)  
        )
    return categort_obj

@router.delete("/category_delete/{get_id}")
async def category_delete(get_id,db:Session=Depends(get_db),
                          user = Depends(user_token_all),
                          lang: str = Depends(get_language)):
    categort_obj = db.query(Category).filter(Category.id == get_id).first()
    if not categort_obj:
                raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail=_("category_not_found", lang)  
        )
    if categort_obj.user_id != user.id:
        raise HTTPException(
            status_code=status.HTTP_403_FORBIDDEN,
            detail=_("permission_denied", lang)  
        )
    db.delete(categort_obj)
    db.commit()
    return JSONResponse(content={"message": _("category_deleted_successfully", lang)})












