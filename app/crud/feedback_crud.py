from fastapi import HTTPException
from sqlalchemy.orm import Session

from app.models.booking_model import Booking
from app.models.feedback_model import Feedback

def addFeedback(user_id:int,booking_id:int,comment:str,rating:int,db:Session):
    booking=db.query(Booking).filter(Booking.user_id==user_id,Booking.id==booking_id,Booking.status.in_(["Ongoing","Completed"])).first()
    if not booking:
        raise HTTPException(status_code=404,detail="Booking not found or you can add feedback only for your bookings")
    feedback=db.query(Feedback).filter(Feedback.booking_id==booking_id).first()
    if feedback:
        raise HTTPException(status_code=403,detail="Feedback already added")
    new_feedback=Feedback(
        booking_id=booking_id,
        comment=comment,
        rating=rating,
        is_testimonial=False
    )
    db.add(new_feedback)
    db.commit()
    db.refresh(new_feedback)
    return new_feedback

def editFeedback(user_id:int,booking_id:int,comment:str,rating:int,db:Session):
    booking=db.query(Booking).filter(Booking.id==booking_id,Booking.user_id==user_id).first()
    if not booking or booking.user_id!=user_id:
        raise HTTPException(status_code=404,detail="Booking not found or you can edit feedback only for your bookings")
    feedback=db.query(Feedback).filter(Feedback.booking_id==booking_id).first()
    if not feedback:
        raise HTTPException(status_code=404,detail="Feedback not found")
    if comment:
        feedback.comment=comment
    if rating:
        feedback.rating=rating
    db.commit()
    db.refresh(feedback)
    return feedback

def addFeedbackToTestimonial(feedback_id:int,db:Session):
    feedback=db.query(Feedback).filter(Feedback.id==feedback_id).first()
    if not feedback:
        raise HTTPException(status_code=404,detail="Feedback not found")
    feedback.is_testimonial=True
    db.commit()
    db.refresh(feedback)
    return {"message":"Feedback added to testimonial"}

def removeFeedbackToTestimonial(feedback_id:int,db:Session):
    feedback=db.query(Feedback).filter(Feedback.id==feedback_id).first()
    if not feedback:
        raise HTTPException(status_code=404,detail="Feedback not found")
    feedback.is_testimonial=False
    db.commit()
    db.refresh(feedback)
    return {"message":"Feedback removed from testimonial"}