from pydantic import BaseModel,Field,field_validator

class UserLoggin(BaseModel):
    username:str = Field(...,min_length=3,max_length=150,description="username logg")
    password:str = Field(...,description="password logg")

class UserRegister(BaseModel):
    username:str = Field(...,min_length=3,max_length=150,description="username register")
    password:str = Field(...,description="password register")
    password_confirn:str = Field(...,description="password_confirn register")

    @field_validator("password_confirn")
    def check_password_confirn(cls,password_confirn,validation):
        if not(password_confirn == validation.data.get("password")):
            raise ValueError("password is not math")
        return password_confirn
    

class TokenRefreshSchema(BaseModel):
    token:str = Field(...,description="token refresh access")