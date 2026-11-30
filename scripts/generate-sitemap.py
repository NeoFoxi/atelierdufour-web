#!/usr/bin/env python3
"""Generates web/sitemap.xml with lastmod set to the build date."""

from datetime import date
from pathlib import Path

BASE_URL = "https://atelierdufour.ch"

# (path, changefreq, priority)
ROUTES = [
    ("", "monthly", "1.0"),
    ("workshops", "monthly", "0.9"),
    ("ton", "monthly", "0.8"),
    ("malen", "monthly", "0.8"),
    ("schatten", "monthly", "0.7"),
    ("fenster", "monthly", "0.7"),
    ("workshop/offenes-atelier", "monthly", "0.6"),
    ("workshop/pappmache", "monthly", "0.6"),
    ("workshop/schoggi-giessen", "monthly", "0.6"),
    ("workshop/siebdruck", "monthly", "0.6"),
    ("ueber-mich", "monthly", "0.5"),
    ("kontakt", "monthly", "0.5"),
    ("impressum", "yearly", "0.3"),
    ("datenschutz", "yearly", "0.3"),
]

lastmod = date.today().isoformat()

urls = "\n".join(
    f"""  <url>
    <loc>{BASE_URL}/{path.rstrip('/')}</loc>
    <lastmod>{lastmod}</lastmod>
    <changefreq>{changefreq}</changefreq>
    <priority>{priority}</priority>
  </url>"""
    for path, changefreq, priority in ROUTES
)

sitemap = f"""<?xml version="1.0" encoding="UTF-8"?>
<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">
{urls}
</urlset>
"""

out = Path(__file__).resolve().parent.parent / "web" / "sitemap.xml"
out.write_text(sitemap, encoding="utf-8")
print(f"Wrote {out} (lastmod={lastmod})")
