from pydantic import Field 
from sqlalchemy import Column, DateTime, Float, ForeignKey, Integer, LargeBinary, String, func 
from sqlalchemy.orm import relationship 
from app.core.database import Base
from app.models.booking_model import booked_rooms

class RoomAmenity(Base):
    __tablename__ = "room_amenity"

    room_id = Column(Integer,ForeignKey("rooms.id"),primary_key=True)
    amenity_id = Column(Integer,ForeignKey("amenities.id"),primary_key=True)

class Room(Base): 
    __tablename__ = "rooms" 
    
    id = Column(Integer,primary_key=True,index=True,autoincrement=True) 
    room_type_id = Column(Integer,ForeignKey("room_types.id")) 
    price = Column(Float,nullable=False) 
    status = Column(String(100),nullable=False) 
    capacity = Column(Integer,nullable=False) 
    details = Column(String(255),nullable=True) 
    image_url = Column(String(255),nullable=False)
    created_at = Column(DateTime(timezone=True), server_default=func.now()) 
    updated_at = Column(DateTime(timezone=True), server_default=func.now(),onupdate=func.now()) 

    room_type = relationship("RoomType",back_populates="room") 
    amenities = relationship("Amenity",secondary=RoomAmenity.__table__,back_populates="room") 
    bookings = relationship("Booking",secondary=booked_rooms,back_populates="rooms")
    
class RoomType(Base): 
    __tablename__ = "room_types" 
    
    id = Column(Integer,primary_key=True,index=True,autoincrement=True) 
    type_name = Column(String(255),nullable=False,unique=True) 
    description = Column(String(255),nullable=True) 
    created_at = Column(DateTime(timezone=True), server_default=func.now()) 
    updated_at = Column(DateTime(timezone=True), server_default=func.now(),onupdate=func.now()) 
    
    room = relationship("Room",back_populates="room_type") 
    
class Amenity(Base): 
    __tablename__ = "amenities" 
    
    id = Column(Integer,primary_key=True,autoincrement=True) 
    name = Column(String(255),nullable=False,unique=True) 
    description = Column(String(255),nullable=True) 
    created_at = Column(DateTime(timezone=True), server_default=func.now()) 
    updated_at = Column(DateTime(timezone=True), server_default=func.now(),onupdate=func.now()) 
    
    room = relationship("Room",secondary=RoomAmenity.__table__,back_populates="amenities")