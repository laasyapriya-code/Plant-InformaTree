from datetime import date
import json
import sqlite3

DEFAULT_DB_PATH = "plant_informatree.db"


def _connect(db_path=DEFAULT_DB_PATH):
    conn = sqlite3.connect(db_path)
    conn.row_factory = sqlite3.Row
    conn.execute(
        """
        CREATE TABLE IF NOT EXISTS plant_passports (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            plant_name TEXT NOT NULL,
            nickname TEXT,
            date_added TEXT NOT NULL,
            last_watered TEXT,
            health_observations TEXT DEFAULT '',
            care_history TEXT NOT NULL DEFAULT '[]',
            growth_notes TEXT DEFAULT ''
        )
        """
    )
    conn.commit()
    return conn


def _row_to_dict(row):
    if row is None:
        return None
    try:
        history = json.loads(row["care_history"]) if row["care_history"] else []
    except json.JSONDecodeError:
        history = []

    return {
        "id": row["id"],
        "plant_name": row["plant_name"],
        "nickname": row["nickname"],
        "date_added": row["date_added"],
        "last_watered": row["last_watered"],
        "health_observations": row["health_observations"],
        "care_history": history,
        "growth_notes": row["growth_notes"],
    }


def _normalise_date_str(value, default_today=False):
    if value is None or value == "":
        return date.today().isoformat() if default_today else None
    if isinstance(value, date):
        return value.isoformat()
    return str(value).strip()


def save_plant_record(plant_record, db_path=DEFAULT_DB_PATH):
    if not isinstance(plant_record, dict) or not str(plant_record.get("plant_name", "")).strip():
        raise ValueError("plant_record must be a dictionary containing a non-empty 'plant_name'.")

    plant_name = str(plant_record["plant_name"]).strip()
    nickname = plant_record.get("nickname")
    date_added = _normalise_date_str(plant_record.get("date_added"), default_today=True)
    last_watered = _normalise_date_str(plant_record.get("last_watered"), default_today=False)
    health_observations = str(plant_record.get("health_observations", "")).strip()
    growth_notes = str(plant_record.get("growth_notes", "")).strip()

    care_history = plant_record.get("care_history", [])
    if not isinstance(care_history, list):
        care_history = [{"date": date_added, "event": "note", "notes": str(care_history)}]

    with _connect(db_path) as conn:
        cursor = conn.execute(
            """
            INSERT INTO plant_passports
                (plant_name, nickname, date_added, last_watered, health_observations, care_history, growth_notes)
            VALUES (?, ?, ?, ?, ?, ?, ?)
            """,
            (
                plant_name,
                nickname,
                date_added,
                last_watered,
                health_observations,
                json.dumps(care_history),
                growth_notes,
            ),
        )
        record_id = cursor.lastrowid
        row = conn.execute("SELECT * FROM plant_passports WHERE id = ?", (record_id,)).fetchone()
    return _row_to_dict(row)


def get_plant_record(record_id, db_path=DEFAULT_DB_PATH):
    with _connect(db_path) as conn:
        row = conn.execute("SELECT * FROM plant_passports WHERE id = ?", (record_id,)).fetchone()
    return _row_to_dict(row)


def get_all_plant_records(db_path=DEFAULT_DB_PATH):
    with _connect(db_path) as conn:
        rows = conn.execute("SELECT * FROM plant_passports ORDER BY id DESC").fetchall()
    return [_row_to_dict(row) for row in rows]


def update_plant_record(record_id, updates, db_path=DEFAULT_DB_PATH):
    existing = get_plant_record(record_id, db_path=db_path)
    if existing is None or not isinstance(updates, dict):
        return None

    allowed_fields = {
        "plant_name",
        "nickname",
        "date_added",
        "last_watered",
        "health_observations",
        "care_history",
        "growth_notes",
    }

    fields = {}
    for key, value in updates.items():
        if key not in allowed_fields:
            continue
        if key in ("date_added", "last_watered"):
            fields[key] = _normalise_date_str(value, default_today=(key == "date_added"))
        elif key == "care_history":
            history = value if isinstance(value, list) else existing["care_history"]
            fields[key] = json.dumps(history)
        else:
            fields[key] = value

    if not fields:
        return existing

    set_clause = ", ".join(f"{col} = ?" for col in fields)
    values = list(fields.values()) + [record_id]

    with _connect(db_path) as conn:
        conn.execute(f"UPDATE plant_passports SET {set_clause} WHERE id = ?", values)
        row = conn.execute("SELECT * FROM plant_passports WHERE id = ?", (record_id,)).fetchone()
    return _row_to_dict(row)


def add_care_history_entry(record_id, event_type, notes, event_date=None, db_path=DEFAULT_DB_PATH):
    existing = get_plant_record(record_id, db_path=db_path)
    if existing is None:
        return None

    entry_date = _normalise_date_str(event_date, default_today=True)
    history = list(existing["care_history"])
    history.append({"date": entry_date, "event": str(event_type).strip(), "notes": str(notes).strip()})

    updates = {"care_history": history}
    if str(event_type).strip().lower() == "watered":
        updates["last_watered"] = entry_date

    return update_plant_record(record_id, updates, db_path=db_path)


def delete_plant_record(record_id, db_path=DEFAULT_DB_PATH):
    with _connect(db_path) as conn:
        cursor = conn.execute("DELETE FROM plant_passports WHERE id = ?", (record_id,))
        return cursor.rowcount > 0


if __name__ == "__main__":
    import os
    import tempfile

    with tempfile.TemporaryDirectory() as tmpdir:
        test_db = os.path.join(tmpdir, "test_passport.db")
        r1 = save_plant_record(
            {
                "plant_name": "Money Plant",
                "nickname": "Balcony Pothos",
                "last_watered": "2026-12-15",
                "health_observations": "Healthy green leaves",
                "growth_notes": "Two new shoots this week",
            },
            db_path=test_db,
        )
        r2 = save_plant_record(
            {
                "plant_name": "Snake Plant",
                "nickname": "Desk Snake",
                "last_watered": "2026-12-10",
                "health_observations": "Firm upright leaves",
            },
            db_path=test_db,
        )
        updated = add_care_history_entry(r1["id"], "watered", "Soil top layer was dry", "2026-12-19", db_path=test_db)
        all_records = get_all_plant_records(db_path=test_db)
        print(f"Saved records count: {len(all_records)}")
        print(f"Updated record last_watered: {updated['last_watered']}, history entries: {len(updated['care_history'])}")
        assert len(all_records) == 2
        assert updated["last_watered"] == "2026-12-19"
        assert delete_plant_record(r2["id"], db_path=test_db) is True
        assert get_plant_record(r2["id"], db_path=test_db) is None
        print("Passport smoke tests passed.")
