import json
import psycopg
from src.config import POSTGRES_HOST, POSTGRES_USER, POSTGRES_PW, POSTGRES_DB
from pathlib import Path

BASE_DIR = Path(__file__).parent

def add_record(record, conn):
    cursor = conn.cursor()

    columns = ', '.join(record.keys())
    placeholders = ', '.join(['%s'] * len(record))
    values = tuple(record.values())

    query = f"INSERT INTO hourly_data ({columns}) VALUES ({placeholders})"
    cursor.execute(query, values)
    conn.commit()

def load_data():
    with open(BASE_DIR / 'data.json','r') as file:
        records = json.load(file)

    with psycopg.connect(
        host=POSTGRES_HOST,
        dbname=POSTGRES_DB,
        user=POSTGRES_USER,
        password=POSTGRES_PW
    ) as conn:
        [add_record(record, conn) for record in records]