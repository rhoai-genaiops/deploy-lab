"""Render the AI501 syllabus PDF from its HTML source.

    pip install playwright && playwright install chromium
    python3 pdf-sources/render.py

Writes src/ai501-syllabus-15-ects.pdf (the file the RDU website serves and the RAG chapter ingests).
"""
from pathlib import Path

from playwright.sync_api import sync_playwright

HERE = Path(__file__).resolve().parent
SOURCE = HERE / "ai501-syllabus.html"
TARGET = HERE.parent / "src" / "ai501-syllabus-15-ects.pdf"

FOOTER = '<div style="width:100%;font-size:8pt;color:#777;text-align:center;"><span class="pageNumber"></span></div>'

with sync_playwright() as p:
    browser = p.chromium.launch()
    page = browser.new_page()
    page.goto(SOURCE.as_uri())
    page.pdf(
        path=str(TARGET),
        format="A4",
        print_background=True,
        prefer_css_page_size=True,
        display_header_footer=True,
        header_template="<div></div>",
        footer_template=FOOTER,
    )
    browser.close()
print(f"wrote {TARGET}")
