import gettext
from pathlib import Path

locales_dir = Path("locales")

for lang in ["en", "fa"]:
    mo_file = locales_dir / lang / "LC_MESSAGES" / "messages.mo"
    print(f"\n Checking {lang}:")
    print(f"   File: {mo_file}")
    print(f"   Exists: {mo_file.exists()}")
    if mo_file.exists():
        print(f"Size: {mo_file.stat().st_size} bytes")
        try:
            trans = gettext.translation(
                "messages",
                localedir=str(locales_dir),
                languages=[lang],
                fallback=True
            )
            result = trans.gettext("login_successful")
            print(f"Loaded successfully: {result}")
        except Exception as e:
            print(f"Error: {e}")