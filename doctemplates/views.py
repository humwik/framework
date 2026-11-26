import json
import sqlite3

from django.shortcuts import render
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent.parent
DB_PATH = BASE_DIR / "data" / "doc_templates.sqlite"


def templates(request):
    conn = sqlite3.connect(str(DB_PATH))
    conn.row_factory = sqlite3.Row
    rows = conn.execute(
        "SELECT id, title, category_id, fields, is_published "
        "FROM templates ORDER BY title"
    ).fetchall()
    conn.close()
    items = []
    for row in rows:
        cat_conn = sqlite3.connect(str(DB_PATH))
        cat_conn.row_factory = sqlite3.Row
        cat = cat_conn.execute(
            "SELECT name FROM categories WHERE id = ?",
            (row["category_id"],),
        ).fetchone()
        cat_conn.close()
        items.append(
            {
                "id": row["id"],
                "title": row["title"],
                "category": {"name": cat["name"] if cat else ""},
                "fields": json.loads(row["fields"]),
                "is_published": bool(row["is_published"]),
                "fields_count": len(json.loads(row["fields"])),
            }
        )
    return render(
        request,
        "doctemplates/template_list.html",
        {"templates": items},
    )


def template_detail(request, template_id):
    conn = sqlite3.connect(str(DB_PATH))
    conn.row_factory = sqlite3.Row
    row = conn.execute(
        "SELECT id, title, category_id, fields, is_published "
        "FROM templates WHERE id = ?",
        (template_id,),
    ).fetchone()
    conn.close()
    if row is None:
        return render(
            request,
            "doctemplates/template_detail.html",
            {"template": None},
            status=404,
        )
    cat_conn = sqlite3.connect(str(DB_PATH))
    cat_conn.row_factory = sqlite3.Row
    cat = cat_conn.execute(
        "SELECT name FROM categories WHERE id = ?",
        (row["category_id"],),
    ).fetchone()
    cat_conn.close()
    fields = json.loads(row["fields"])
    template = {
        "id": row["id"],
        "title": row["title"],
        "category": {"name": cat["name"] if cat else ""},
        "fields": fields,
        "is_published": bool(row["is_published"]),
    }
    return render(
        request,
        "doctemplates/template_detail.html",
        {"template": template},
        status=200,
    )
