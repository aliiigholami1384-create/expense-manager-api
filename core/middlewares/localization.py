from fastapi import Request
from starlette.middleware.base import BaseHTTPMiddleware
from core.i18n import Translator

class LocalizationMiddleware(BaseHTTPMiddleware):
    """Middleware zur Erkennung der Benutzersprache"""
    async def dispatch(self, request: Request, call_next):

        lang = request.query_params.get("lang")
        
        if not lang:
            accept_language = request.headers.get("Accept-Language")
            if accept_language:
                lang = accept_language.split(",")[0].strip()
                lang = lang[:2].lower()
        
        if not lang or lang not in Translator.get_supported_languages():
            lang = Translator.get_default_language()
        
        request.state.language = lang
        
        response = await call_next(request)
        
        response.headers["Content-Language"] = lang
        
        return response