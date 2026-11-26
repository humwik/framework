import sqlite3

from django.shortcuts import render
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent.parent
DB_PATH = BASE_DIR / "data" / "doc_templates.sqlite"


def categories(request):
    conn = sqlite3.connect(str(DB_PATH))
    conn.row_factory = sqlite3.Row
    rows = conn.execute(
        "SELECT id, name FROM categories ORDER BY name"
    ).fetchall()
    conn.close()
    return render(
        request,
        "categories/category_list.html",
        {"categories": rows},
    )
