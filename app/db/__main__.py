from app.db.collections import ensure_indexes
from app.db.mongo import get_db

if __name__ == "__main__":
    db = get_db()
    ensure_indexes(db)
    print(db.list_collection_names())
    print(db["devices"].index_information())
