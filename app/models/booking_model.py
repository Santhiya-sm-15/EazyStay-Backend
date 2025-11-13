from sqlalchemy import Column, DateTime, ForeignKey, Integer, String, Table, func
from app.core.database import Base
from sqlalchemy.orm import relationship

booked_rooms = Table(
    "booked_rooms",
    Base.metadata,
    Column("booking_id", Integer, ForeignKey("bookings.id", ondelete="CASCADE"),primary_key=True),
    Column("room_id", Integer, ForeignKey("rooms.id", ondelete="CASCADE"),primary_key=True),
)

class Booking(Base):
    __tablename__ = "bookings"

    id = Column(Integer, primary_key=True, index=True, autoincrement=True)
    checkin = Column(DateTime(timezone=True))
    checkout = Column(DateTime(timezone=True))
    user_id = Column(Integer,ForeignKey("users.id"))
    status = Column(String(255),nullable=False)
    booked_at = Column(DateTime(timezone=True), server_default=func.now()) 
    updated_at = Column(DateTime(timezone=True), server_default=func.now(),onupdate=func.now()) 

    rooms = relationship("Room",secondary=booked_rooms,back_populates="bookings")
    payments = relationship("Payment", back_populates="booking")
    user = relationship("User",back_populates="bookings")
    feedback = relationship("Feedback",back_populates="booking")
    refund = relationship("Refund",back_populates="booking")