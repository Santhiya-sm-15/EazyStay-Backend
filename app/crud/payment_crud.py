from fastapi import BackgroundTasks, HTTPException, Request, Response
from sqlalchemy.orm import Session
from app.crud.coupon_crud import getApplicableCoupons
from app.models.booking_model import Booking
from app.models.coupon_model import Coupon, CouponUser
from app.models.payment_model import Payment, Refund
from app.utils.notifications import send_booking_confirmation_email

def makePayment(user_id:int,booking_id:int,payment_mode:str,coupon_id:str,db:Session,request:Request,response:Response,background_tasks: BackgroundTasks):
    try:
        booking=db.query(Booking).filter(Booking.id==booking_id,Booking.status.in_(["Upcoming","Rescheduled"])).first()
        if not booking:
            raise HTTPException(status_code=404,detail="Booking not found")
        if booking.user_id!=user_id:
            raise HTTPException(status_code=403,detail="You can make payment only for ypur bookings")
        amount = None
        if request.cookies.get("booking_amount"):
            amount = round(float(request.cookies.get("booking_amount")), 2)
            if coupon_id:
                coupon=db.query(Coupon).filter(Coupon.coupon_id==coupon_id).first()
                if not coupon:
                    raise HTTPException(status_code=404,detail="Coupon not found. Enter valid ID")
                applicable_coupons=[coupon for coupon in getApplicableCoupons(booking.user_id,db) if coupon.coupon_id==coupon_id]
                if applicable_coupons:
                    amount-=(amount*applicable_coupons[0].discount_percentage/100)
                    db.add(CouponUser(coupon_id=coupon_id,user_id=booking.user_id))
                else:
                    raise HTTPException(status_code=403,detail="Coupon not applicable")
        if request.cookies.get("extra_payment"):
            amount = round(float(request.cookies.get("extra_payment")), 2)
        if amount is None:
            raise HTTPException(status_code=403, detail="No payment amount needed")
        new_transaction=Payment(
            booking_id=booking_id,
            payment_mode=payment_mode,
            amount=amount,
            status="Completed"
        )
        db.add(new_transaction)
        db.commit()
        db.refresh(new_transaction)
        if request.cookies.get("booking_amount"):
            response.delete_cookie("booking_amount")
        if request.cookies.get("extra_payment"):
            response.delete_cookie("extra_payment")
        background_tasks.add_task(
            send_booking_confirmation_email,
            booking.user.email,
            booking.user.name,
            booking_id,
            booking.checkin,
            booking.checkout,
            [room.id for room in booking.rooms],
            amount
        )
        return {
            "id":new_transaction.id,
            "booking_id":booking_id,
            "payment_mode":payment_mode,
            "amount":amount,
            "coupon_id":coupon_id,
            "status":"Completed",
            "paid_at":new_transaction.paid_at
        }
    except Exception as error:
        db.rollback()
        print("Payment failed:", str(error))
        raise HTTPException(status_code=500, detail=str(error))
    
def getAllRefunds(db:Session):
    refunds=db.query(Refund).all()
    if not refunds:
        raise HTTPException(status_code=404,detail="No refunds found")
    return refunds