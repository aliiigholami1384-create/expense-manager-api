import gettext
from pathlib import Path
from fastapi import Request
from typing import Optional


LOCALES_DIR = Path(__file__).parent.parent / "locales"

class Translator:
    """Manager für Übersetzungen mit Mehrsprachunterstützung"""
    
    _translators = {}
    _supported_languages = ["en", "fa"]
    _default_language = "en"
    
    @classmethod
    def get_translator(cls, language: str = None) -> gettext.GNUTranslations:
        """Holt den Übersetzer für die gewünschte Sprache"""
        if not language or language not in cls._supported_languages:
            language = cls._default_language
        
        if language not in cls._translators:
            try:
                translation = gettext.translation(
                    "messages",
                    localedir=str(LOCALES_DIR),
                    languages=[language],
                    fallback=True
                )
                cls._translators[language] = translation
            except FileNotFoundError:
                cls._translators[language] = gettext.NullTranslations()
        
        return cls._translators[language]
    
    @classmethod
    def translate(cls, message: str, language: str = None, **kwargs) -> str:
        """Übersetzt eine Nachricht in die gewünschte Sprache"""
        translator = cls.get_translator(language)
        translated = translator.gettext(message)
        
        
        if kwargs:
            try:
                translated = translated.format(**kwargs)
            except (KeyError, ValueError):
                pass
        
        return translated
    
    @classmethod
    def get_supported_languages(cls) -> list:
        """Gibt die Liste der unterstützten Sprachen zurück"""
        return cls._supported_languages
    
    @classmethod
    def get_default_language(cls) -> str:
        """Gibt die Standardsprache zurück"""
        return cls._default_language


def _(message: str, language: str = None, **kwargs) -> str:
    """Kurze Hilfsfunktion für Übersetzungen"""
    return Translator.translate(message, language, **kwargs)


async def get_language(request: Request) -> str:
    """FastAPI Dependency zum Abrufen der Benutzersprache"""
    return getattr(request.state, "language", Translator.get_default_language())