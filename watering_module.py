from datetime import date, datetime, timedelta
import sqlite3

from plant_database import get_plant_info

DEFAULT_DB_PATH = "plant_informatree.db"
SOIL_CHECK_NOTE = (
    "Check the soil moisture before watering. Weather, humidity, pot size, and soil mix "
    "all affect how quickly a plant dries out."
)


def _connect(db_path=DEFAULT_DB_PATH):
    conn = sqlite3.connect(db_path)
    conn.row_factory = sqlite3.Row
    conn.execute(
        """
        CREATE TABLE IF NOT EXISTS watering_records (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            plant_name TEXT NOT NULL,
            nickname TEXT,
            last_watered TEXT NOT NULL,
            interval_days INTEGER NOT NULL,
            next_check_date TEXT NOT NULL,
            notes TEXT DEFAULT ''
        )
        """
    )
    conn.commit()
    return conn


def _parse_date(value):
    if isinstance(value, datetime):
        return value.date()
    if isinstance(value, date):
        return value
    if isinstance(value, str):
        return date.fromisoformat(value.strip())
    raise ValueError("last_watered must be a date object or an ISO date string (YYYY-MM-DD).")


def _resolve_interval(plant_name, interval_days):
    if interval_days is not None:
        days = int(interval_days)
        if days <= 0:
            raise ValueError("interval_days must be a positive integer.")
        return days

    info = get_plant_info(plant_name)
    if info and info.get("water_interval_days"):
        return int(info["water_interval_days"])
    return 7


def calculate_next_watering(plant_name, last_watered, interval_days=None):
    base_date = _parse_date(last_watered)
    days = _resolve_interval(plant_name, interval_days)
    return base_date + timedelta(days=days)


def _row_to_status(row, reference_date=None):
    if row is None:
        return None
    today = _parse_date(reference_date) if reference_date is not None else date.today()
    next_check = _parse_date(row["next_check_date"])
    days_remaining = (next_check - today).days

    if days_remaining < 0:
        status = f"Overdue for soil check by {abs(days_remaining)} day(s)"
    elif days_remaining == 0:
        status = "Check soil moisture today"
    else:
        status = f"Next soil check in {days_remaining} day(s)"

    return {
        "id": row["id"],
        "plant_name": row["plant_name"],
        "nickname": row["nickname"],
        "last_watered": row["last_watered"],
        "interval_days": row["interval_days"],
        "next_check_date": row["next_check_date"],
        "days_remaining": days_remaining,
        "status": status,
        "reminder_note": SOIL_CHECK_NOTE,
        "notes": row["notes"],
    }


def record_watering(plant_name, watered_date=None, interval_days=None, nickname=None, notes="", db_path=DEFAULT_DB_PATH):
    if not isinstance(plant_name, str) or not plant_name.strip():
        raise ValueError("plant_name must be a non-empty string.")

    last_watered_date = _parse_date(watered_date) if watered_date is not None else date.today()
    days = _resolve_interval(plant_name, interval_days)
    next_check = calculate_next_watering(plant_name, last_watered_date, days)

    with _connect(db_path) as conn:
        cursor = conn.execute(
            """
            INSERT INTO watering_records
                (plant_name, nickname, last_watered, interval_days, next_check_date, notes)
            VALUES (?, ?, ?, ?, ?, ?)
            """,
            (
                plant_name.strip(),
                nickname,
                last_watered_date.isoformat(),
                days,
                next_check.isoformat(),
                str(notes).strip(),
            ),
        )
        record_id = cursor.lastrowid
        row = conn.execute("SELECT * FROM watering_records WHERE id = ?", (record_id,)).fetchone()
    return _row_to_status(row)


def get_watering_status(record_id, reference_date=None, db_path=DEFAULT_DB_PATH):
    with _connect(db_path) as conn:
        row = conn.execute("SELECT * FROM watering_records WHERE id = ?", (record_id,)).fetchone()
    return _row_to_status(row, reference_date=reference_date)


def get_all_watering_reminders(reference_date=None, db_path=DEFAULT_DB_PATH):
    with _connect(db_path) as conn:
        rows = conn.execute("SELECT * FROM watering_records ORDER BY next_check_date ASC").fetchall()
    return [_row_to_status(row, reference_date=reference_date) for row in rows]


def update_watering_record(record_id, last_watered, interval_days=None, notes=None, db_path=DEFAULT_DB_PATH):
    with _connect(db_path) as conn:
        existing = conn.execute("SELECT * FROM watering_records WHERE id = ?", (record_id,)).fetchone()
        if existing is None:
            return None

        last_watered_date = _parse_date(last_watered)
        days = _resolve_interval(existing["plant_name"], interval_days if interval_days is not None else existing["interval_days"])
        next_check = calculate_next_watering(existing["plant_name"], last_watered_date, days)
        updated_notes = existing["notes"] if notes is None else str(notes).strip()

        conn.execute(
            """
            UPDATE watering_records
            SET last_watered = ?, interval_days = ?, next_check_date = ?, notes = ?
            WHERE id = ?
            """,
            (last_watered_date.isoformat(), days, next_check.isoformat(), updated_notes, record_id),
        )
        row = conn.execute("SELECT * FROM watering_records WHERE id = ?", (record_id,)).fetchone()
    return _row_to_status(row)


if __name__ == "__main__":
    import os
    import tempfile

    next_date = calculate_next_watering("Money Plant", "2026-12-12", 7)
    print(f"Money Plant next soil check: {next_date} (type: {type(next_date).__name__})")
    assert next_date == date(2026, 12, 19)

    with tempfile.TemporaryDirectory() as tmpdir:
        test_db = os.path.join(tmpdir, "test_watering.db")
        rec = record_watering("Snake Plant", "2026-12-05", nickname="Window Snake", db_path=test_db)
        status = get_watering_status(rec["id"], reference_date="2026-12-19", db_path=test_db)
        print(f"Status: {status['status']} | Note: {status['reminder_note']}")
        assert status["status"] == "Check soil moisture today"

        updated = update_watering_record(rec["id"], "2026-12-19", notes="Soil was dry; watered", db_path=test_db)
        print(f"Updated next check: {updated['next_check_date']}")
        assert updated["next_check_date"] == "2027-01-02"
        print("Watering smoke tests passed.")
