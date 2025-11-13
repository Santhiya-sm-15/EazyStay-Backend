from sqlalchemy import Boolean, Column, DateTime, ForeignKey, Integer, String, func
from app.core.database import Base
from sqlalchemy.orm import relationship

class Feedback(Base):
    __tablename__ = "feedbacks"

    id = Column(Integer,primary_key=True,index=True,autoincrement=True)
    booking_id = Column(Integer,ForeignKey("bookings.id"),nullable=False)
    comment = Column(String(255),nullable=False)
    rating = Column(Integer,nullable=False)
    is_testimonial = Column(Boolean,nullable=False)
    created_at = Column(DateTime(timezone=True), server_default=func.now()) 
    updated_at = Column(DateTime(timezone=True), server_default=func.now(), onupdate=func.now())

    booking = relationship("Booking",back_populates="feedback")