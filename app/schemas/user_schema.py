from datetime import date, datetime
import re
from typing import Optional
from pydantic import BaseModel, ConfigDict, EmailStr, field_validator

class UserBase(BaseModel):
    name:str
    email:EmailStr
    date_of_birth:date
    mobile_number:str

    @field_validator("mobile_number")
    def validate_mobile_number(cls, mobile_number):
        pattern = re.compile(r"^[6-9]\d{9}$")
        if not pattern.match(mobile_number):
            raise ValueError("Invalid mobile number format.")
        return mobile_number
    
    @field_validator("date_of_birth")
    def validate_dob(cls, dob):
        today = date.today()
        if dob > today:
            raise ValueError("Date of birth cannot be after today.")
        age = today.year - dob.year - ((today.month, today.day) < (dob.month, dob.day))
        if age < 18:
            raise ValueError("User must be at least 18 years old.")
        return dob

class UserCreate(UserBase):
    password:str

    @field_validator("password")
    def validate_password(cls, password):
        pattern = re.compile(r"^(?=.*[a-z])(?=.*[A-Z])(?=.*\d)(?=.*[@$!%*#?&])[A-Za-z\d@$!#%*?&]{6,}$")
        if not pattern.match(password):
            raise ValueError("Password must be at least 6 characters long, include one uppercase, one lowercase, one digit, and one special character.")
        return password

class UserUpdate(BaseModel):
    name:Optional[str]=None
    email:Optional[EmailStr]=None
    date_of_birth:Optional[date]=None
    mobile_number:Optional[str]=None

    @field_validator("date_of_birth")
    def validate_dob(cls, dob):
        if dob:
            today = date.today()
            if dob > today:
                raise ValueError("Date of birth cannot be after today.")
            age = today.year - dob.year - ((today.month, today.day) < (dob.month, dob.day))
            if age < 18:
                raise ValueError("User must be at least 18 years old.")
        return dob

    @field_validator("mobile_number")
    def validate_mobile_number(cls, mobile_number):
        if mobile_number:
            pattern = re.compile(r"^[6-9]\d{9}$")
            if not pattern.match(mobile_number):
                raise ValueError("Invalid mobile number format.")
        return mobile_number    

class UserResponse(UserBase):
    model_config = ConfigDict(from_attributes=True)
    id:int
    role_id:int
    status:str
    created_at:datetime
    updated_at:datetime

class PasswordReset(BaseModel):
    email:str
    password:str

    @field_validator("password")
    def validate_password(cls, password):
        pattern = re.compile(r"^(?=.*[a-z])(?=.*[A-Z])(?=.*\d)(?=.*[@$!%*#?&])[A-Za-z\d@$!#%*?&]{6,}$")
        if not pattern.match(password):
            raise ValueError("Password must be at least 6 characters long, include one uppercase, one lowercase, one digit, and one special character.")
        return password

class RoleBase(BaseModel):
    role_name:str

class RoleResponse(RoleBase):
    model_config = ConfigDict(from_attributes=True)
    id:int
    created_at:datetime

class ScopeCreate(BaseModel):
    scope:str
    description:str

class ScopeResponse(ScopeCreate):
    model_config = ConfigDict(from_attributes=True)
    id:int
    created_at:datetime