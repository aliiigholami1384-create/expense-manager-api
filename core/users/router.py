from fastapi import APIRouter,Depends,HTTPException,status,Response,Request
from fastapi.responses import JSONResponse
from core.database import get_db
from sqlalchemy.orm import Session
from users.models import UserModel,Token
from users.schemas import *
from auth.jtoken import generate_token,refresh_token,token_info_refresh

router = APIRouter(tags=["users"],prefix="/users")

@router.post("/user_logg")
async def user_logg(request:UserLoggin,response: Response, db:Session = Depends(get_db)):
    user_check = db.query(UserModel).filter_by(username= request.username.lower()).first()
    if not user_check:
        raise HTTPException(status_code=status.HTTP_401_UNAUTHORIZED,detail="username is False")
    if not user_check.hash_check(request.password):
        raise HTTPException(status_code=status.HTTP_401_UNAUTHORIZED,detail="password is False")
    
    access_token = generate_token(user_check.id)
    refresh_tokens=  refresh_token(user_check.id)
    response.set_cookie(
        key="access_token", 
        value=access_token, 
        httponly=True,
        secure=False, 
        samesite="lax",
        max_age=60*15)
    response.set_cookie(
        key="refresh_token",
        value=refresh_tokens,
        httponly=True,
        secure=False,
        samesite="lax",
        max_age=3600*24*7)

    return {
        "detail": "Logged in successfully", 
        "access_token": access_token,
        "refresh_token": refresh_tokens
    }

    # token_accec = generate_token(user_id =user_check.id)
    # user_token = db.query(Token).filter(Token.user_id == user_check.id).first()
    # if user_token:
    #     user_token.token = token_accec
    #     new_token = user_token
    # else:
    #     new_token = Token(user_id = user_check.id,token = token_accec)
    #     db.add(new_token)
    # db.commit()
    # db.refresh(new_token)
    # return JSONResponse(content={"message":"successfuly","token":new_token.token})
    
    

@router.post("/user_register")
async def user_register(request:UserRegister,db:Session = Depends(get_db)):
    username_chek = db.query(UserModel).filter_by(username= request.username.lower()).first()
    if username_chek:
        raise HTTPException(status_code=status.HTTP_409_CONFLICT,detail="username is an database")
    
    user_obj = UserModel(username = request.username.lower())
    user_obj.hash_log(request.password)
    db.add(user_obj)
    db.commit()
    return JSONResponse(content={"message":"user register sucessfuly"})


@router.post("/token_refresch_access")
async def token_refresch_access(request:Request,response: Response,db:Session = Depends(get_db)):
    user_token =token_info_refresh(request)
    add_token =  generate_token(user_token)
    response.set_cookie(
        key="access_token",
        value=add_token,
        httponly=True,
        samesite="lax",
        max_age=60*15
    )
    return {"message": "Access token refreshed successfully", "token_refresh_access": add_token}


@router.post("/logout")
async def logout(response: Response):
    # پاک کردن اکسس توکن
    response.delete_cookie(key="access_token")

    # پاک کردن رفرش توکن
    response.delete_cookie(key="refresh_token")

    return {"message": "Logged out successfully. Cookies have been cleared."}