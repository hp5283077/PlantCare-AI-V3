
import sqlite3
from pathlib import Path
from datetime import datetime

BASE_DIR = Path(__file__).resolve().parent.parent

DATA_DIR = BASE_DIR / "data"
DATA_DIR.mkdir(exist_ok=True)

DB_PATH = DATA_DIR / "plantcare.db"


def initialize_database():

    with sqlite3.connect(DB_PATH) as conn:

        conn.execute("""
            CREATE TABLE IF NOT EXISTS predictions (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                image_name TEXT NOT NULL,
                plant TEXT NOT NULL,
                predicted_class TEXT NOT NULL,
                health_status TEXT NOT NULL,
                confidence REAL NOT NULL,
                reliability TEXT NOT NULL,
                created_at TEXT NOT NULL
            )
        """)


def save_prediction(image_name, result):

    initialize_database()

    with sqlite3.connect(DB_PATH) as conn:

        conn.execute("""
            INSERT INTO predictions (
                image_name,
                plant,
                predicted_class,
                health_status,
                confidence,
                reliability,
                created_at
            )
            VALUES (?, ?, ?, ?, ?, ?, ?)
        """, (
            image_name,
            result["plant"],
            result["predicted_class"],
            result["health_status"],
            result["confidence"],
            result["confidence_level"],
            datetime.now().strftime(
                "%Y-%m-%d %H:%M:%S"
            )
        ))


def get_predictions():

    initialize_database()

    with sqlite3.connect(DB_PATH) as conn:

        conn.row_factory = sqlite3.Row

        rows = conn.execute("""
            SELECT * FROM predictions
            ORDER BY id DESC
        """).fetchall()

        return [dict(row) for row in rows]


def delete_prediction(prediction_id):

    initialize_database()

    with sqlite3.connect(DB_PATH) as conn:

        conn.execute(
            "DELETE FROM predictions WHERE id = ?",
            (prediction_id,)
        )


def clear_history():

    initialize_database()

    with sqlite3.connect(DB_PATH) as conn:

        conn.execute("DELETE FROM predictions")


if __name__ == "__main__":

    initialize_database()

    print("=" * 50)
    print("PLANTCARE AI V3 - DATABASE TEST")
    print("=" * 50)

    print("Database initialized successfully!")
    print("Database location:", DB_PATH)
    print("Total records:", len(get_predictions()))

    print("=" * 50)
    print("Database test completed!")
