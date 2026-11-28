"""Zip the public site for upload to Hostinger (hPanel → File Manager or website setup).

usage: python scripts/package.py   →  dist/shoessmile-site.zip
Contains only what the server needs: the HTML pages, assets/ and .htaccess.
"""
import zipfile
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
OUT = ROOT / "dist" / "shoessmile-site.zip"

files = sorted(ROOT.glob("*.html")) + [ROOT / ".htaccess"] + sorted(p for p in (ROOT / "assets").rglob("*") if p.is_file())
OUT.parent.mkdir(exist_ok=True)
with zipfile.ZipFile(OUT, "w", zipfile.ZIP_DEFLATED) as z:
    for f in files:
        z.write(f, f.relative_to(ROOT).as_posix())
print(f"wrote {OUT.relative_to(ROOT)} ({len(files)} files, {OUT.stat().st_size // 1024} KB)")
