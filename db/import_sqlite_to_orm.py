import os
import sys
import sqlite3
from pathlib import Path

import django  # noqa: E402
from django.db import transaction  # noqa: E402

BASE_DIR = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(BASE_DIR))
os.environ.setdefault("DJANGO_SETTINGS_MODULE", "doc_templates.settings")
django.setup()

from categories.models import Category  # noqa: E402
from users.models import User  # noqa: E402
from doctemplates.models import Template  # noqa: E402
from documents.models import Document  # noqa: E402

SOURCE_DB = BASE_DIR / "data" / "doc_templates.sqlite"


def main():
    if not SOURCE_DB.exists():
        raise FileNotFoundError(str(SOURCE_DB))
    with sqlite3.connect(SOURCE_DB) as conn:
        conn.row_factory = sqlite3.Row
        categories = conn.execute(
            "SELECT id, name FROM categories ORDER BY id"
        ).fetchall()
        users = conn.execute(
            "SELECT id, name, email FROM users ORDER BY id"
        ).fetchall()
        templates = conn.execute(
            "SELECT id, title, category_id, fields, is_published "
            "FROM templates ORDER BY id"
        ).fetchall()
        documents = conn.execute(
            "SELECT id, template_id, user_id, created_date, is_cancelled "
            "FROM documents ORDER BY id"
        ).fetchall()

    with transaction.atomic():
        for row in categories:
            Category.objects.update_or_create(
                pk=row["id"], defaults={"name": row["name"]}
            )
        for row in users:
            User.objects.update_or_create(
                pk=row["id"],
                defaults={"name": row["name"], "email": row["email"]},
            )
        for row in templates:
            Template.objects.update_or_create(
                pk=row["id"],
                defaults={
                    "title": row["title"],
                    "category_id": row["category_id"],
                    "fields": row["fields"],
                    "is_published": bool(row["is_published"]),
                },
            )
        for row in documents:
            Document.objects.update_or_create(
                pk=row["id"],
                defaults={
                    "template_id": row["template_id"],
                    "user_id": row["user_id"],
                    "created_date": row["created_date"],
                    "is_cancelled": bool(row["is_cancelled"]),
                },
            )
    print("import done")
    print("categories:", Category.objects.count())
    print("users:", User.objects.count())
    print("templates:", Template.objects.count())
    print("documents:", Document.objects.count())


if __name__ == "__main__":
    main()
