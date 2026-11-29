from typing import Annotated

from fastapi import APIRouter, HTTPException, Path

from app.db import Conn
from app.repositories import shipments_repo
from app.schemas import ShipmentIn, ShipmentOut

router = APIRouter(prefix="/shipments", tags=["shipments"])



@router.post("", response_model=ShipmentOut, status_code=201)
def create_shipment(s: ShipmentIn, conn: Conn):
    return shipments_repo.create(conn=conn, s=s)


@router.get("", response_model=list[ShipmentOut])
def list_shipment(conn: Conn, supplier: str | None = None):
    return shipments_repo.list_all(conn=conn, supplier=supplier)


@router.get("/{shipment_id}", response_model=ShipmentOut)
def get_shipment(shipment_id: Annotated[int, Path(gt=0)], conn: Conn):
    shipment = shipments_repo.get_by_id(conn=conn, shipment_id=shipment_id)
    if shipment is None:
        raise HTTPException(status_code=404, detail="Shipment not found")
    return shipment


@router.delete("/{shipment_id}", status_code=204)
def delete_shipment(shipment_id: Annotated[int, Path(gt=0)], conn: Conn):
    if not shipments_repo.delete(conn=conn, shipment_id=shipment_id):
        raise HTTPException(status_code=404, detail="Shipment not found")