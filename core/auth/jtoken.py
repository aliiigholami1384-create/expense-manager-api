from fastapi import Depends,HTTPException,status,Request
from fastapi.security import HTTPAuthorizationCredentials,HTTPBearer
from users.models import UserModel
from core.database import get_db
from sqlalchemy.orm import Session
import jwt
from jwt.exceptions import InvalidSignatureError,DecodeError
from core.config import setting
from datetime import datetime,timedelta
from core.i18n import _

auth_scheme = HTTPBearer()

def user_token_all(request: Request,
                   token_header:HTTPAuthorizationCredentials=Depends(auth_scheme)
                    ,db:Session=Depends(get_db)):


    lang = getattr(request.state, "language", "en")
    token = request.cookies.get("access_token")

    if not token and token_header:
        token = token_header.credentials
    if not token:
                 raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail=_("access_token_missing", lang)
        )
    try:
        decoded = jwt.decode(token,setting.JWT_SECRET_KEY, algorithms=["HS256"])
        user_id = decoded.get("user_id",None)
        if not user_id:
                        raise HTTPException(
                status_code=status.HTTP_401_UNAUTHORIZED,
                detail=_("access_token_invalid", lang)
            )
        if decoded.get("type") != "access":
                        raise HTTPException(
                status_code=status.HTTP_401_UNAUTHORIZED,
                detail=_("access_token_invalid", lang)
            )
        if datetime.now() > datetime.fromtimestamp(decoded.get("exp")):
            raise HTTPException(
                status_code=status.HTTP_401_UNAUTHORIZED,
                detail=_("token_expired", lang)
            )
            

        user_obj = db.query(UserModel).filter_by(id= user_id).first()
        if not user_obj:
            raise HTTPException(
                status_code=status.HTTP_401_UNAUTHORIZED,
                detail=_("username_not_found", lang)
            )
        return user_obj
    
    except InvalidSignatureError:
                raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail=_("invalid_signature", lang)
        )
    except DecodeError:
                raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail=_("invalid_token_decode", lang)
        )
    except Exception as e:
                raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail=f"{_('auth_error', lang)}: {str(e)}"
        )
    
def generate_token(user_id, expir:int = 60*5)->str:
    date = datetime.utcnow()
    payload = {
        "type":"access",
        "user_id":user_id,
        "iat":date,
        "exp": date + timedelta(seconds=expir)
    }
    return jwt.encode(payload,setting.JWT_SECRET_KEY,algorithm="HS256")
    

def refresh_token(user_id, expir:int = 3600*24*7)->str:
    date = datetime.utcnow()
    payload = {
        "type":"refresh",
        "user_id":user_id,
        "iat":date,
        "exp": date + timedelta(seconds=expir)
    }
    return jwt.encode(payload,setting.JWT_SECRET_KEY,algorithm="HS256")



def token_info_refresh(request: Request):
        
    lang = getattr(request.state, "language", "en")
    token = request.cookies.get("refresh_token")
    if not token:
                raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail=_("refresh_token_missing", lang)
        )
    try:
        decoded = jwt.decode(token,setting.JWT_SECRET_KEY, algorithms=["HS256"])
        user_id = decoded.get("user_id")
        if not user_id:
                    raise HTTPException(
                status_code=status.HTTP_401_UNAUTHORIZED,
                detail=_("refresh_token_invalid", lang)
            )
        if decoded.get("type") != "refresh":
                    raise HTTPException(
                status_code=status.HTTP_401_UNAUTHORIZED,
                detail=_("refresh_token_invalid", lang)
            )
        if datetime.now() > datetime.fromtimestamp(decoded.get("exp")):
            raise HTTPException(
                status_code=status.HTTP_401_UNAUTHORIZED,
                detail=_("token_expired", lang)
            )
                

            
        return user_id
        
    except InvalidSignatureError:
            raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail=_("invalid_signature", lang)
        )
    except DecodeError:
            raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail=_("invalid_token_decode", lang)
        )
    except Exception as e:
            raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail=f"{_('auth_error', lang)}: {str(e)}"
        )





