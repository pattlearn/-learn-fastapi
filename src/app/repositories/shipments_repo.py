import sqlite3

from app.schemas import ShipmentIn



def create(conn: sqlite3.Connection, s: ShipmentIn) -> dict:
    cursor = conn.execute(
        "INSERT INTO shipments (part_number, quantity, supplier, internal_cost) "
        "VALUES (?, ?, ?, ?)",
        (s.part_number, s.quantity, s.supplier, s.internal_cost)
    )
    conn.commit()
    return {"id": cursor.lastrowid, **s.model_dump()}

def get_by_id(conn: sqlite3.Connection, shipment_id: int) -> dict | None:
    row = conn.execute(
        "SELECT id, part_number, quantity, supplier FROM shipments WHERE id = ?",
        (shipment_id,),
    ).fetchone()
    return dict(row) if row else None

def list_all(conn: sqlite3.Connection, supplier: str | None = None) -> list[dict]:
    sql = "SELECT id, part_number, quantity, supplier FROM shipments"
    params: tuple = ()
    if supplier is not None:
        sql += " WHERE supplier  = ?"
        params = (supplier,)
    rows = conn.execute(sql, params).fetchall()
    return [dict(r) for r in rows]

def delete(conn: sqlite3.Connection, shipment_id: int) -> bool:
    cursor = conn.execute(
        "DELETE FROM shipments WHERE id = ?",
        (shipment_id,),
    )
    conn.commit()
    return cursor.rowcount > 0