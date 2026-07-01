from fastapi import FastAPI,Depends
from contextlib import asynccontextmanager
from users.router import router as user_router
from auth.jtoken import user_token_all
from category.router import router as category_router
from expenses.router import router as expenses_router
from middlewares.localization import LocalizationMiddleware
from core.i18n import get_language, _

@asynccontextmanager
async def lifespan(app:FastAPI):
    print("started Application")
    yield
    print("shutdown Application")

app = FastAPI(
    title="Expense Manager API",
    description="Mehrsprachige API für Ausgabenverwaltung",
    version="1.0.0",
    lifespan=lifespan
)



app.add_middleware(LocalizationMiddleware)

app.include_router(user_router)
app.include_router(category_router)
app.include_router(expenses_router)



@app.get("/private")
async def private_route(
    user=Depends(user_token_all),
    lang: str = Depends(get_language)
):
    return {
        "message": _("login_successful", lang),
        "user": str(user),
        "language": lang
    }



@app.get("/languages")
async def get_supported_languages():
    from core.i18n import Translator
    return {
        "supported_languages": Translator.get_supported_languages(),
        "default_language": Translator.get_default_language(),
        "current_languages": {
            "en": "English",
            "fa": "فارسی (Persian)"
        }
    }


@app.get("/")
async def root(lang: str = Depends(get_language)):
    return {
        "status": "ok",
        "message": _("login_successful", lang),
        "language": lang
    }









