import asyncio
import json
from fastapi import WebSocket, WebSocketDisconnect
from app.core.database import SessionLocal
from app.models.booking_model import Booking
from app.models.room_model import Room
from app.models.user_model import User

# Store connected websocket clients
clients = set()

async def  getDashboard(websocket:WebSocket):
    await websocket.accept()
    clients.add(websocket)
    try:
        while True:
            db = SessionLocal() 
            # Fetch data from DB
            bookings = db.query(Booking).all()
            rooms = db.query(Room).all()
            users = db.query(User).all()

            # Prepare data
            data = {
                "bookings": [
                    {
                        "id": booking.id,
                        "user": getattr(booking.user, "email", "N/A"),
                        "selectedRooms": [r.id for r in booking.rooms],
                        "checkin": booking.checkin.strftime("%Y-%m-%d"),
                        "status": booking.status,
                        "total": sum(p.amount for p in booking.payments) if booking.payments else 0 - sum(p.amount for p in booking.refund) if booking.refund else 0 if booking.status!="Cancelled" else 0
                    }
                    for booking in bookings
                ],
                "rooms": [{"id": r.id, "type": r.room_type.type_name} for r in rooms],
                "users": [{"id": u.id, "name": u.name} for u in users],
            }

            # Send to client
            await websocket.send_text(json.dumps(data))

            # Push updates every 5 seconds
            await asyncio.sleep(5)
    except WebSocketDisconnect:
        clients.remove(websocket)