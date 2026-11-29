import sqlite3
from typing import Annotated

from fastapi import Depends

from app.config import settings

DB_PATH = settings.db_path

def init_db():
    conn = sqlite3.connect(DB_PATH)
    conn.execute(
        """
        CREATE TABLE IF NOT EXISTS shipments (
            id              INTEGER PRIMARY KEY AUTOINCREMENT,
            part_number     TEXT    NOT NULL,
            quantity        INTEGER NOT NULL,
            supplier        TEXT    NOT NULL,
            internal_cost   REAL    NOT NULL
        )
        """
    )
    
    conn.commit()
    conn.close()
    
def get_conn():
    conn = sqlite3.connect(DB_PATH, check_same_thread=False)
    conn.row_factory = sqlite3.Row          # Can use col name instead of index
    try:
        yield conn
    finally:
        conn.close()
        
Conn = Annotated[sqlite3.Connection, Depends(get_conn)]
    
