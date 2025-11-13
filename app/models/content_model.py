from datetime import datetime
import re
from typing import List, Optional
from fastapi import UploadFile
from pydantic import BaseModel, ConfigDict, EmailStr, Field, field_validator

class Home(BaseModel):
    title:str
    hero_text:str
    background_image:UploadFile
    logo_image:UploadFile

class HomeUpdate(BaseModel):
    title:Optional[str]=None
    hero_text:Optional[str]=None 

class HomeResponse(BaseModel):
    id:str
    hero_text:str
    background_image_url:str
    logo_image_url:str
    created_at:datetime
    updated_at:datetime

class About(BaseModel):
    title:str
    content:str

class AboutUpdate(BaseModel):
    title:Optional[str]=None
    content:Optional[str]=None

class AboutResponse(About):
    id:str
    created_at:datetime
    updated_at:datetime
    model_config = ConfigDict(from_attributes=True)

class Gallery(BaseModel):
    image:UploadFile
    alternative_text:str

class GalleryResponse(BaseModel):
    id:str
    image_url:str
    alternative_text:str
    created_at:datetime
    updated_at:datetime
    model_config = ConfigDict(from_attributes=True)

class Facility(BaseModel):
    facility_name:str
    image:UploadFile
    alternative_text:str

class FacilityResponse(BaseModel):
    id:str
    facility_name:str
    image_url:str
    alternative_text:str
    created_at:datetime
    updated_at:datetime

class Address(BaseModel):
    door_number:str
    street_name:str
    village:str
    city:str
    pincode:str
    state:str
    country:str

    @field_validator("door_number")
    def validate_door_number(cls, door_number):
        pattern = re.compile(r"^[A-Za-z0-9/-]{1,10}$")
        if not pattern.match(door_number):
            raise ValueError("Invalid door number format. Use only letters, numbers, '/', or '-'.")
        return door_number

    @field_validator("pincode")
    def validate_pincode(cls, pincode):
        pattern = re.compile(r"^\d{6}$")
        if not pattern.match(pincode):
            raise ValueError("Invalid pincode format.")
        return pincode

class Social_Media(BaseModel):
    name:str
    icon:UploadFile
    link:str

class Social_Media_Response(BaseModel):
    name:str
    icon_url:str
    link:str

class Social_Media_Update(BaseModel):
    link:str

class Contact(BaseModel):
    email_id:EmailStr
    mobile_number:str
    address:Address

    @field_validator("mobile_number")
    def validate_mobile_number(cls, mobile_number):
        pattern = re.compile(r"^\d{10}$")
        if not pattern.match(mobile_number):
            raise ValueError("Invalid mobile number format.")
        return mobile_number

class ContactUpdate(BaseModel):
    email_id:Optional[EmailStr]=None
    mobile_number:Optional[str]=None
    address:Optional[Address]=None

    @field_validator("mobile_number")
    def validate_mobile_number(cls, mobile_number):
        if mobile_number:
            pattern = re.compile(r"^\d{10}$")
            if not pattern.match(mobile_number):
                raise ValueError("Invalid mobile number format.")
        return mobile_number

class ContactResponse(BaseModel):
    id:str
    email_id:EmailStr
    mobile_number:str
    address:Address
    social_media_links:List[Social_Media_Response]
    created_at:datetime
    updated_at:datetime
    

class TermsAndCondition(BaseModel):
    term:str
    condition:str

class TermsAndConditionUpdate(BaseModel):
    term:Optional[str]=None
    condition:Optional[str]=None

class TermsAndConditionResponse(TermsAndCondition):
    id:str
    created_at:datetime
    updated_at:datetime
    model_config = ConfigDict(from_attributes=True)

class CancellationPolicy(BaseModel):
    days_before:int=Field(gt=0)
    percentage:float=Field(ge=0,le=100)

class CancellationPolicyUpdate(BaseModel):
    days_before:Optional[int]=Field(None,gt=0)
    percentage:Optional[float]=Field(None,ge=0,le=100)

class CancellationPolicyResponse(CancellationPolicy):
    id:str
    created_at:datetime
    updated_at:datetime
    model_config = ConfigDict(from_attributes=True)