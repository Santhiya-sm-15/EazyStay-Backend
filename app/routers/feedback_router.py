from fastapi import APIRouter, Depends
from app.auth.jwt_handler import get_current_user, require_scope
from app.crud.feedback_crud import addFeedback, addFeedbackToTestimonial, editFeedback, removeFeedbackToTestimonial
from app.core.dependencies import get_db
from app.schemas.feedback_schema import FeedbackBase, FeedbackResponse, FeedbackUpdate
from sqlalchemy.orm import Session

feedback_router=APIRouter(prefix="/feedback",tags=["Feedbacks"])

@feedback_router.post("/add/{booking_id}",response_model=FeedbackResponse,description="Give a feedback for after checkout",dependencies=[Depends(require_scope(["feedback:write"]))])
def add_feedback(params:FeedbackBase=Depends(),db:Session=Depends(get_db),payload=Depends(get_current_user)):
    booking_id=params.booking_id
    comment=params.comment
    rating=params.rating
    return addFeedback(payload["id"],booking_id,comment,rating,db)

@feedback_router.put("/edit",response_model=FeedbackResponse,description="Edit Feedback's comment and rating",dependencies=[Depends(require_scope(["feedback:write"]))])
def edit_feedback(params:FeedbackUpdate=Depends(),db:Session=Depends(get_db),payload=Depends(get_current_user)):
    booking_id=params.booking_id
    comment=params.comment
    rating=params.rating
    return editFeedback(payload["id"],booking_id,comment,rating,db)

@feedback_router.put("/add-to-testimonial/{feedback_id}",description="Add Feedback to Testimonial. Accessible only to admins.",dependencies=[Depends(require_scope(["admin:full"]))])
def add_feedback_to_testimonial(feedback_id:int,db:Session=Depends(get_db)):
    return addFeedbackToTestimonial(feedback_id,db)

@feedback_router.put("/remove-from-testimonial/{feedback_id}",description="Remove Feedback from Testimonial. Accessible only to admins.",dependencies=[Depends(require_scope(["admin:full"]))])
def remove_feedback_from_testimonial(feedback_id:int,db:Session=Depends(get_db)):
    return removeFeedbackToTestimonial(feedback_id,db)