from fastapi import FastAPI, HTTPException, status, Depends
from sqlalchemy.orm import Session
from sqlalchemy import text
from database import get_db
from schemals import ShipmentUpdate
from service import update_shipment_service

app = FastAPI()

@app.get("/test_connection")
def test_connection(db: Session = Depends(get_db)):
    try:
        db.execute(text("SELECT 1"))

        return {
            "message": "Kết nối thành công"
        }
    
    except Exception as e:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail=f"Kết nối không thành công. Lỗi {e}"
        )
    
@app.put("/shipments/{shipment_id}")
def update_shipment(shipment_id: int, shipment_update: ShipmentUpdate, db: Session = Depends(get_db)):
    result = update_shipment_service(db, shipment_id, shipment_update)

    return {
        "status_code": 200,
        "message": "Update shipment successfully",
        "data": {
            "id": result.id,
            "tracking_code": result.tracking_code,
            "receiver_name": result.receiver_name,
            "delivery_address": result.delivery_address
        }
    }