from datetime import date 
from typing import List 
from fastapi import HTTPException 
from fastapi.responses import JSONResponse
from sqlalchemy.orm import Session 
from app.models.booking_model import Booking 
from app.models.payment_model import Payment, Refund
from app.models.room_model import Room
from app.core.database import cancellation_policies_collection

def getTaxAmount(price:float):
    tax=0
    if price>7500:
        tax=18
    elif price>=1001 and price<=7500:
        tax=5
    return tax/100 * price

#calculate amount for particular booking 
def calculateAmount(checkin:date,checkout:date,rooms:List[int],db:Session): 
    number_of_days = (checkout - checkin).days
    if number_of_days == 0:
        number_of_days=1

    booked_rooms = db.query(Room).filter(Room.id.in_(rooms)).all()

    if not booked_rooms:
        raise HTTPException(status_code=404, detail="No valid rooms found")

    total_price = sum(room.price * number_of_days for room in booked_rooms) #room price per day x number of days 
    tax = getTaxAmount(total_price) 
    return total_price + tax #total amount to be paid + tax

def bookRooms(user_id:int,checkin:date,checkout:date,rooms:List[int],db:Session): 
    booked_room = db.query(Booking).filter(Booking.checkin<=checkout,Booking.checkout>=checkin,Booking.status.in_(["Upcoming","Rescheduled","Ongoing"])).all() 
    booked_room_ids = [] 
    for booking in booked_room: 
        booked_room_ids.extend([r.id for r in booking.rooms]) 

    booked_room_ids = list(set(booked_room_ids)) 
    available_rooms = [room.id for room in db.query(Room).filter(Room.id.notin_(booked_room_ids)).all() ]
    if not all(room in available_rooms for room in rooms): 
        raise HTTPException(status_code=403,detail="Some rooms not available") 
    
    selected_rooms = db.query(Room).filter(Room.id.in_(rooms)).all() 
    new_booking = Booking( 
        checkin=checkin, 
        checkout=checkout, 
        user_id=user_id, 
        status = "Upcoming", 
        rooms=selected_rooms 
    ) 
    db.add(new_booking) 
    db.commit() 
    db.refresh(new_booking) 
    price=calculateAmount(checkin, checkout, rooms, db)
    response = JSONResponse(content={
        "id": new_booking.id,
        "user_id": user_id,
        "checkin": checkin.isoformat(),
        "checkout": checkout.isoformat(),
        "rooms": rooms,
        "price": price,
        "status": new_booking.status,
        "booked_at": new_booking.booked_at.isoformat(),
        "updated_at": new_booking.updated_at.isoformat()
    })
    response.set_cookie("booking_amount",str(price))
    return response
    
def getAvailableRooms(checkin:date,checkout:date,number_of_rooms:int,number_of_people:List[int],db:Session): 
    booked_room = db.query(Booking).filter(Booking.checkin<=checkout,Booking.checkout>=checkin,Booking.status.in_(["Upcoming","Rescheduled","Ongoing"])).all() 
    booked_room_ids = [] 
    for booking in booked_room: 
        booked_room_ids.extend([r.id for r in booking.rooms]) 

    booked_room_ids = list(set(booked_room_ids)) 
    available_rooms = db.query(Room).filter(Room.id.notin_(booked_room_ids),Room.capacity>=min(number_of_people),Room.status!="Maintenance").all() 
    
    if not available_rooms: 
        raise HTTPException(status_code=404,detail=f"No rooms are available") 
    if len(available_rooms)<number_of_rooms: 
        raise HTTPException(status_code=403,detail=f"Only {len(available_rooms)} rooms are available") 
    rooms_data = [] 
    for room in available_rooms: 
        amenities = [a.name for a in room.amenities] 
        rooms_data.append({ 
            "room_id": room.id, 
            "type_name": room.room_type.type_name, 
            "price": room.price, 
            "capacity": room.capacity, 
            "amenities": amenities, 
            "details": room.details, 
            "status": room.status 
        }) 
    return rooms_data 

def rescheduleBooking(user_id:int,booking_id:int,checkin:date,checkout:date,db:Session): 
    booking = db.query(Booking).filter(Booking.id==booking_id,Booking.status=="Upcoming").first() 
    if not booking: 
        raise HTTPException(status_code=404,detail="Booking not found (Invalid booking ID or Can be rescheduled once)") 
    if booking.user_id!=user_id: 
        raise HTTPException(status_code=403,detail="You can reschedule only your bookings.") 
    
    booked_rooms=[room.id for room in booking.rooms]    
    overlapping_bookings = db.query(Booking).filter(Booking.id!=booking_id,Booking.checkin<=checkout,Booking.checkout>=checkin,Booking.status.notin_(["Cancelled"])).all() 
    unavailable_rooms = [] 
    for booking in overlapping_bookings: 
        unavailable_rooms.extend([r.id for r in booking.rooms]) 

    unavailable_rooms = list(set(unavailable_rooms) & set(booked_rooms)) 
    if unavailable_rooms: 
        raise HTTPException(status_code=403,detail=f"Rooms with room id {unavailable_rooms} are not available. You may cancel the room and book again.") 
    
    amount = calculateAmount(checkin,checkout,booked_rooms,db)
    payment=db.query(Payment).filter(Payment.booking_id==booking_id).first()
    if not payment:
        raise HTTPException(status_code=404,detail="Payment should be done first.")
    rescheduled_booking={
        "id":booking_id,
        "checkin":checkin.isoformat(),
        "checkout":checkout.isoformat(),
        "status":"Rescheduled",
        "rooms":booked_rooms
    }
    diff=amount-payment.amount
    if diff<0:
        refund=abs(diff)*0.80
        rescheduled_booking["refund"]=refund
        db.add(Refund(booking_id=booking_id,amount=refund))
    elif diff>0:
        rescheduled_booking["extra_payment"]=diff
    response=JSONResponse(content=rescheduled_booking)
    if rescheduled_booking.get("extra_payment"):
        response.set_cookie("extra_payment",str(rescheduled_booking["extra_payment"]))
    booking.checkin=checkin 
    booking.checkout=checkout 
    booking.status="Rescheduled" 
    db.commit() 
    db.refresh(booking) 
    return response 

async def getRefundPercentage(days_before:int):
    result = await cancellation_policies_collection.find_one({"days_before":{"$lte":days_before}},sort=[("days",-1)])
    return result["percentage"] if result else 0

async def cancelBooking(user_id:int,booking_id:int,rooms:List[int],db:Session): 
    booking = db.query(Booking).filter(Booking.id==booking_id,Booking.status.in_(["Upcoming","Rescheduled"])).first() 
    if not booking: 
        raise HTTPException(status_code=404,detail="Booking not found (Invalid booking ID or Cannot be cancelled)") 
    if booking.user_id!=user_id: 
        raise HTTPException(status_code=403,detail="You can cancel only your bookings.") 
    booked_room_ids=[r.id for r in booking.rooms] 
    if not all(room_id in booked_room_ids for room_id in rooms): 
        raise HTTPException(status_code=403,detail="Enter correct booked rooms id's")

    number_of_days = max((booking.checkout - booking.checkin).days,1)
    cancelled_booking={
        "id":booking_id,
        "checkin":booking.checkin,
        "checkout":booking.checkout
    }
    price=None
    if len(rooms)==len(booked_room_ids): 
        price=sum(room.price * number_of_days for room in booking.rooms)
        booking.status="Cancelled" 
        cancelled_booking["status"]="Cancelled"
        cancelled_booking["cancelled_rooms"]=rooms
    else: 
        price=sum(room.price * number_of_days for room in booking.rooms if room.id in rooms)
        booking.rooms=[room for room in booking.rooms if room.id not in rooms] 
        cancelled_booking["booked_rooms"]=[room.id for room in booking.rooms if room.id not in rooms]
        cancelled_booking["cancelled_rooms"]=rooms
    days_before =(booking.checkin.date()-date.today()).days
    refund_percentage=await getRefundPercentage(days_before)
    if refund_percentage>0:
        refund=round(price*refund_percentage/100,2)
        cancelled_booking["refund"]=refund
        db.add(Refund(booking_id=booking_id,amount=refund))
    db.commit() 
    db.refresh(booking) 
    return cancelled_booking

def markCheckin(booking_id:int,db:Session):
    booking=db.query(Booking).filter(Booking.id==booking_id,Booking.status.in_(["Upcoming","Rescheduled"])).first()
    if not booking:
        raise HTTPException(status_code=404,detail="No booking found. Enter valid booking id")
    if booking.checkin.date()!=date.today():
        raise HTTPException(status_code=400,detail="Cannot checkin today")
    booking.status="Ongoing"
    db.commit()
    db.refresh(booking)
    return {"booking_id":booking_id,"status":booking.status}

def markCheckout(booking_id:int,db:Session):
    booking=db.query(Booking).filter(Booking.id==booking_id,Booking.status.in_(["Ongoing"])).first()
    if not booking:
        raise HTTPException(status_code=404,detail="No booking found. Enter valid booking id")
    booking.status="Completed"
    db.commit()
    db.refresh(booking)
    return {"booking_id":booking_id,"status":booking.status}

def getUserBookings(user_id:int,db:Session):
    bookings=db.query(Booking).filter(Booking.user_id==user_id).all()
    if not bookings:
        raise HTTPException(status_code=404,detail="No bookings found")
    return bookings

def getAllBookings(db:Session):
    bookings=db.query(Booking).all()
    if not bookings:
        raise HTTPException(status_code=404,detail="No bookings found")
    return bookings

def getBookings(bookings:List[Booking],sort_by:str,sort_order:str):
    reverse = sort_order == "Descending"
    if sort_by == "Date":
        bookings.sort(key=lambda x: getattr(x, "booked_at", None), reverse=reverse)
    elif sort_by == "Price":
        bookings.sort(key=lambda x: getattr(x.payments, "price", 0), reverse=reverse)
    bookings_list=[]
    for booking in bookings:
        bookings_list.append({
        "id": booking.id,
        "user_id": booking.user_id,
        "checkin": booking.checkin,
        "checkout": booking.checkout,
        "rooms": [room.id for room in booking.rooms],
        "status": booking.status,
        "booked_at": booking.booked_at,
        "updated_at": booking.updated_at
    })
    if len(bookings_list)==0:
        raise HTTPException(status_code=404,detail="No matchings found")
    return bookings_list

def filterBookings(bookings:List[Booking],status:List[str],from_date:date,to_date:date):
    filtered_bookings = []
    for booking in bookings:
        if booking.status not in status:
            continue
        if from_date and booking.checkin.date() < from_date:
            continue
        if to_date and booking.checkout.date() > to_date:
            continue
        filtered_bookings.append({
            "id": booking.id,
            "user_id": booking.user_id,
            "checkin": booking.checkin,
            "checkout": booking.checkout,
            "rooms": [room.id for room in booking.rooms],
            "status": booking.status,
            "booked_at": booking.booked_at,
            "updated_at": booking.updated_at
        })
    if len(filtered_bookings)==0:
        raise HTTPException(status_code=404,detail="No matchings found")
    return filtered_bookings