from datetime import date, datetime, timedelta
from typing import List
from pydantic import BaseModel, ConfigDict, Field, field_validator, model_validator

class BookingCreate(BaseModel):
    checkin:date = Field(description="Enter date in mentioned format YYYY-MM-DD")
    checkout:date = Field(description="Enter date in mentioned format YYYY-MM-DD")

    @field_validator("checkin") 
    def validate_checkin(cls, checkin): 
        if checkin: 
            today = date.today() 
            if checkin<today: 
                raise ValueError("Check-in date should be from today") 
        return checkin 
    
    @field_validator("checkout") 
    def validate_checkout(cls, checkout, info): 
        checkin=info.data.get("checkin")
        if checkout: 
            today = date.today() 
            if checkout<today: 
                raise ValueError("Check-out date should be from today") 
            if checkout<checkin: 
                raise ValueError("Checkout date should be after checkin") 
        return checkout
    
class BookingResponse(BookingCreate):
    id:int
    status:str
    user_id:int
    price:float
    booked_at:datetime
    updated_at:datetime
    model_config = ConfigDict(from_attributes=True)

class RescheduleRequest(BaseModel):
    booking_id:int
    checkin:date = Field(description="Enter date in mentioned format YYYY-MM-DD")
    checkout:date = Field(description="Enter date in mentioned format YYYY-MM-DD")

    @field_validator("checkin") 
    def validate_checkin(cls, checkin): 
        if checkin: 
            today = date.today() 
        if checkin<today: 
            raise ValueError("Check-in date should be from today") 
        return checkin 
    
    @field_validator("checkout") 
    def validate_checkout(cls, checkout, info): 
        checkin=info.data.get("checkin")
        if checkout: 
            today = date.today() 
            if checkout<today: 
                raise ValueError("Check-out date should be from today") 
            if checkout<checkin: 
                raise ValueError("Checkout date should be after checkin") 
        return checkout
    
class BookingStatusResponse(BaseModel):
    booking_id: int
    status: str