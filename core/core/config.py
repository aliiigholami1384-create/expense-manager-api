from pydantic_settings import BaseSettings,SettingsConfigDict

class Setting(BaseSettings):
    FAST_API_DB_URL:str
    JWT_SECRET_KEY:str
    

    model_config = SettingsConfigDict(env_file=".env")

setting = Setting()