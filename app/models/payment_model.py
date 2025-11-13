import uuid
from sqlalchemy import UUID, Column, Date, DateTime, Float, ForeignKey, Integer, String, func 
from app.core.database import Base 
from sqlalchemy.orm import relationship 

class Payment(Base): 
    __tablename__ = "payments" 
    
    id = Column(UUID(as_uuid=True), primary_key = True, index = True, default=uuid.uuid4) 
    payment_mode = Column(String(255), nullable = False) 
    booking_id = Column(Integer,ForeignKey("bookings.id")) 
    amount = Column(Float, nullable = False) 
    status = Column(String(255),nullable=False)
    paid_at = Column(DateTime(timezone = True), server_default = func.now()) 
    
    booking = relationship("Booking",back_populates = "payments") 

class Refund(Base):
    __tablename__ = "refunds"

    id = Column(UUID(as_uuid=True), primary_key=True,index=True,default=uuid.uuid4)
    booking_id = Column(Integer, ForeignKey("bookings.id"))
    amount = Column(Float, nullable=False)
    refund_at = Column(DateTime(timezone = True), server_default = func.now())

    booking=relationship("Booking",back_populates="refund")