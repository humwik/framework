import sqlite3

from django.shortcuts import render
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent.parent
DB_PATH = BASE_DIR / "data" / "doc_templates.sqlite"


def documents(request):
    conn = sqlite3.connect(str(DB_PATH))
    conn.row_factory = sqlite3.Row
    rows = conn.execute(
        "SELECT d.id, d.template_id, d.user_id, d.created_date, "
        "d.is_cancelled, t.title AS template_title, u.name AS user_name "
        "FROM documents d "
        "JOIN templates t ON d.template_id = t.id "
        "JOIN users u ON d.user_id = u.id "
        "ORDER BY d.id"
    ).fetchall()
    conn.close()
    items = []
    for row in rows:
        items.append(
            {
                "id": row["id"],
                "template": {"title": row["template_title"]},
                "user": {"name": row["user_name"]},
                "created_date": row["created_date"],
                "is_cancelled": bool(row["is_cancelled"]),
            }
        )
    return render(
        request,
        "documents/document_list.html",
        {"documents": items},
    )


def document_detail(request, document_id):
    conn = sqlite3.connect(str(DB_PATH))
    conn.row_factory = sqlite3.Row
    row = conn.execute(
        "SELECT d.id, d.template_id, d.user_id, d.created_date, "
        "d.is_cancelled, t.title AS template_title, "
        "u.name AS user_name "
        "FROM documents d "
        "JOIN templates t ON d.template_id = t.id "
        "JOIN users u ON d.user_id = u.id "
        "WHERE d.id = ?",
        (document_id,),
    ).fetchone()
    conn.close()
    if row is None:
        return render(
            request,
            "documents/document_detail.html",
            {"document": None},
            status=404,
        )
    document = {
        "id": row["id"],
        "template": {"title": row["template_title"]},
        "user": {"name": row["user_name"]},
        "created_date": row["created_date"],
        "is_cancelled": bool(row["is_cancelled"]),
    }
    return render(
        request,
        "documents/document_detail.html",
        {"document": document},
        status=200,
    )
