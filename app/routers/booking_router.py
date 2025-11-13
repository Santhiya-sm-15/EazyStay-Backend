from datetime import date, timedelta 
from typing import List, Literal, Optional 
from fastapi import APIRouter, Depends, Form, HTTPException, Query 
from sqlalchemy.orm import Session 
from app.auth.jwt_handler import get_current_user, require_scope 
from app.crud.booking_crud import bookRooms, cancelBooking, filterBookings, getAllBookings, getAvailableRooms, getBookings, getUserBookings, markCheckin, markCheckout, rescheduleBooking 
from app.core.dependencies import get_db 
from app.schemas.booking_schema import BookingCreate, BookingResponse, RescheduleRequest 
from app.schemas.room_schema import RoomsData 

booking_router = APIRouter(prefix="/bookings",tags=["Bookings"]) 

@booking_router.post("/book-room",response_model=BookingResponse,description="Anyone can book room. Payment should be done after booking to complete the process.",dependencies=[Depends(require_scope(["bookings:write"]))]) 
def book_room(params:BookingCreate,rooms:List[int]=Query(...),db:Session=Depends(get_db),payload=Depends(get_current_user)): 
    checkin=params.checkin
    checkout=params.checkout
    if len(rooms)==0:
        raise HTTPException(status_code=403,detail="Atleast one room should be selected")
    if len(rooms)!=len(set(rooms)):
        raise HTTPException(status_code=403,detail="Rooms should be unique")
    return bookRooms(payload["id"],checkin,checkout,rooms,db) 

@booking_router.get("/available-rooms",response_model=List[RoomsData],description="Check available rooms based on check-in and check-out date") 
def get_available_rooms(checkin:date=Query(description="Enter date in mentioned format YYYY-MM-DD"),
    checkout:date=Query(description="Enter date in mentioned format YYYY-MM-DD"),number_of_rooms:int=1,
    number_of_people:List[int]=Query(description="Enter number of people in each room"),db:Session=Depends(get_db)): 
    today=date.today()
    if checkin<today:
        raise HTTPException(status_code=400,detail="Check-in date must be from today")
    if checkout<today:
        raise HTTPException(status_code=400,detail="Check-out date must be from today")
    if(checkout<checkin):
        raise HTTPException(status_code=400,detail="Check-out date should be after checkin")
    if(number_of_rooms!=len(number_of_people)):
        raise HTTPException(status_code=400,detail="Length of number_of_people must be equal to number_of_rooms")
    if any(p <= 0 for p in number_of_people):
        raise HTTPException(status_code=400,detail="Each room should have atleast 1 person")
    if max(number_of_people)>5:
        raise HTTPException(status_code=400,detail="Maximum 5 in a room. Cannot be more than that")
    return getAvailableRooms(checkin,checkout,number_of_rooms,number_of_people,db)

@booking_router.put("/reschedule/{booking_id}",response_model=BookingResponse,description="Bookings can be rescheduled. Only the particular user can reschedule. If dates are extended, extra payment need to be done. If dates are shrinked, refund process will be done. If some rooms are available, you can cancel an rebook",dependencies=[Depends(require_scope(["bookings:write"]))])
def reschedule_booking(params:RescheduleRequest=Depends(),db:Session=Depends(get_db),payload=Depends(get_current_user)):
    booking_id=params.booking_id
    checkin=params.checkin
    checkout=params.checkout
    return rescheduleBooking(payload["id"],booking_id,checkin,checkout,db)

@booking_router.put("/cancel/{booking_id}",description="Rooms can be cancelled fully or partially. Only that particular user can cancel. Cancelling two days before checkin can receive 80% without tax. Otherwise 60% without tax",dependencies=[Depends(require_scope(["bookings:write"]))])
async def cancel_booking(booking_id:int,rooms:List[int]=Query(description="Enter room id's for cancelling"),db:Session=Depends(get_db),payload=Depends(get_current_user)):
    if len(rooms)==0:
        raise HTTPException(status_code=403,detail="Atleast one room should be entered to cancel")
    elif len(rooms)!=len(set(rooms)):
        raise HTTPException(status_code=403,detail="Room id's should be unique")
    return await cancelBooking(payload["id"],booking_id,rooms,db)

@booking_router.put("/check-in/{bookind_id}",description="Mark checkin when the guest arrives",dependencies=[Depends(require_scope(["admin:full"]))])
def mark_checkin(booking_id:int,db:Session=Depends(get_db)):
    return markCheckin(booking_id,db)

@booking_router.put("/check-out/{booking_id}",description="Mark checkout when the guest leaves",dependencies=[Depends(require_scope(["admin:full"]))])
def mark_checkout(booking_id:int,db:Session=Depends(get_db)):
    return markCheckout(booking_id,db)

@booking_router.get("/",description="User will get their bookings,Admin will get all bookings")
def get_bookings(sort_by:Literal["Date","Price"],sort_order:Literal["Ascending","Descending"],db:Session=Depends(get_db),payload=Depends(get_current_user)):
    if payload["role_id"]==1:
        bookings= getUserBookings(payload["id"],db)
    else:
        bookings= getAllBookings(db)
    return getBookings(bookings,sort_by,sort_order)

@booking_router.get("/filter",description="Filter bookings based on status")
def filter_bookings(status: List[Literal["Upcoming", "Completed", "Rescheduled", "Cancelled", "Ongoing"]] = Query(..., description="Filter by one or more statuses"),
    from_date: Optional[date] = Query(None, description="Start date for filtering (YYYY-MM-DD)"),
    to_date: Optional[date] = Query(None, description="End date for filtering (YYYY-MM-DD)"),
    db: Session = Depends(get_db),payload=Depends(get_current_user)):
    if payload["role_id"]==1:
        bookings= getUserBookings(payload["id"],db)
    else:
        bookings= getAllBookings(db)
    return filterBookings(bookings,status,from_date,to_date)