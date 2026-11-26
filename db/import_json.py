import json
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

from db.database import get_connection  # noqa: E402

BASE_DIR = Path(__file__).resolve().parent.parent
DATA_DIR = BASE_DIR / "data"


def load_json(name):
    path = DATA_DIR / f"{name}.json"
    with open(path, encoding="utf-8") as file:
        return json.load(file)


def import_categories(conn):
    rows = [(item["id"], item["name"]) for item in load_json("categories")]
    conn.executemany(
        "INSERT INTO categories (id, name) VALUES (?, ?)", rows
    )


def import_users(conn):
    rows = [
        (item["id"], item["name"], item["email"])
        for item in load_json("users")
    ]
    conn.executemany(
        "INSERT INTO users (id, name, email) VALUES (?, ?, ?)", rows
    )


def import_templates(conn):
    rows = []
    for item in load_json("templates"):
        import json as _json
        rows.append(
            (
                item["id"],
                item["title"],
                item["category_id"],
                _json.dumps(
                    item["fields"], ensure_ascii=False
                ),
                int(item["is_published"]),
            )
        )
    conn.executemany(
        "INSERT INTO templates (id, title, category_id, "
        "fields, is_published) "
        "VALUES (?, ?, ?, ?, ?)",
        rows,
    )


def import_documents(conn):
    rows = []
    for item in load_json("documents"):
        rows.append(
            (
                item["id"],
                item["template_id"],
                item["user_id"],
                item["created_date"],
                int(item["is_cancelled"]),
            )
        )
    conn.executemany(
        "INSERT INTO documents (id, template_id, user_id, "
        "created_date, is_cancelled) "
        "VALUES (?, ?, ?, ?, ?)",
        rows,
    )


def main():
    conn = get_connection()
    try:
        import_categories(conn)
        import_users(conn)
        import_templates(conn)
        import_documents(conn)
        conn.commit()
    except Exception:
        conn.rollback()
        raise
    finally:
        conn.close()


if __name__ == "__main__":
    main()
