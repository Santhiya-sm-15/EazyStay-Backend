from typing import List
from fastapi import APIRouter, Depends, HTTPException
from fastapi.responses import FileResponse
from sqlalchemy import Date, cast
from sqlalchemy.orm import Session
from reportlab.lib.pagesizes import A4
from reportlab.pdfgen import canvas
import os
from datetime import datetime

from app.core.dependencies import get_db
from app.models.booking_model import Booking, booked_rooms
from app.models.user_model import User

REPORT_DIR = "app/reports"
os.makedirs(REPORT_DIR, exist_ok=True)

def downloadUsersReport(status:List[str],from_date :datetime,to_date:datetime,db: Session):
    users = db.query(User)
    if status:
        users=users.filter(User.status.in_(status))
    if from_date:
        users=users.filter(cast(User.created_at, Date)>=from_date)
    if to_date:
        users=users.filter(cast(User.created_at, Date)<=to_date)
    users=users.all()

    # Create a new PDF file
    filename = f"user_report_{datetime.now().strftime('%Y%m%d_%H%M%S')}.pdf"
    filepath = os.path.join(REPORT_DIR, filename)

    c = canvas.Canvas(filepath, pagesize=A4)
    width, height = A4

    # Title
    c.setFont("Helvetica-Bold", 16)
    c.drawString(200, height - 50, "User Report")

    # Table header
    y = height - 100
    c.setFont("Helvetica-Bold", 12)
    c.drawString(50, y, "ID")
    c.drawString(100, y, "Name")
    c.drawString(250, y, "Email")
    c.drawString(450, y, "Created At")

    # Table rows
    c.setFont("Helvetica", 11)
    y -= 20

    if not users:
        c.drawString(250,y,"No users")
    else:
        for user in users:
            c.drawString(50, y, str(user.id))
            c.drawString(100, y, user.name or "")
            c.drawString(250, y, user.email or "")
            c.drawString(450, y, user.created_at.strftime("%Y-%m-%d") if user.created_at else "")
            y -= 20
            if y < 50:  # next page if needed
                c.showPage()
                y = height - 50

    c.save()

    # Return as downloadable file
    return FileResponse(
        path=filepath,
        filename=filename,
        media_type="application/pdf"
    )

def downloadBookingsReport(status:List[str],from_date :datetime,to_date:datetime,db: Session):
    bookings = db.query(Booking)
    if status:
        bookings=bookings.filter(Booking.status.in_(status))
    if from_date:
        bookings=bookings.filter(cast(Booking.created_at, Date)>=from_date)
    if to_date:
        bookings=bookings.filter(cast(Booking.created_at, Date)<=to_date)
    bookings=bookings.all()

    # Create a new PDF file
    filename = f"bookings_report_{datetime.now().strftime('%Y%m%d_%H%M%S')}.pdf"
    filepath = os.path.join(REPORT_DIR, filename)

    c = canvas.Canvas(filepath, pagesize=A4)
    width, height = A4

    # Title
    c.setFont("Helvetica-Bold", 16)
    c.drawString(200, height - 50, "Bookings Report")

    # Table header
    y = height - 100
    c.setFont("Helvetica-Bold", 12)
    headers = ["ID", "User Email", "Check-in", "Check-out", "Rooms", "Amount", "Status"]
    x_positions = [50, 100, 220, 300, 380, 460, 520]

    for x, header in zip(x_positions, headers):
        c.drawString(x, y, header)

    # Table rows
    c.setFont("Helvetica", 11)
    y -= 20

    if not bookings:
        c.drawCentredString(width / 2, y, "No bookings found.")
    else:
        for booking in bookings:
            # Extract data safely
            booking_id = str(booking.id)
            user_email = getattr(booking.user, "email", "N/A")
            checkin = booking.checkin.strftime("%Y-%m-%d") 
            checkout = booking.checkout.strftime("%Y-%m-%d") if booking.checkout else "-"
            room_ids = [r.room_id for r in db.query(booked_rooms).filter(booked_rooms.c.booking_id==booking.id).all()]
            amount = sum(p.amount for p in booking.payments)
            status_value = booking.status

            # Draw row
            row_data = [booking_id, user_email, checkin, checkout, room_ids, amount, status_value]
            for x, value in zip(x_positions, row_data):
                c.drawString(x, y, str(value))
            y -= 20
            if y < 50:  # next page if needed
                c.showPage()
                y = height - 50

    c.save()

    # Return as downloadable file
    return FileResponse(
        path=filepath,
        filename=filename,
        media_type="application/pdf"
    )