import polib
from pathlib import Path

def compile_all():
    locales_dir = Path("locales")
    
    print("Searching for PO files...")
    
    for lang_dir in locales_dir.iterdir():
        if lang_dir.is_dir():
            po_file = lang_dir / "LC_MESSAGES" / "messages.po"
            mo_file = lang_dir / "LC_MESSAGES" / "messages.mo"
            
            if po_file.exists():
                print(f"\n Processing: {po_file}")
                try:
                    po = polib.pofile(str(po_file))
                    
                    print(f"   Found {len(po)} translations")
                    
                    po.save_as_mofile(str(mo_file))
                    
                    size = mo_file.stat().st_size
                    print(f"Created: {mo_file} ({size} bytes)")
                    
                except Exception as e:
                    print(f"Error: {e}")
            else:
                print(f"PO file not found: {po_file}")
    
    print("\n Done!")

if __name__ == "__main__":
    compile_all()