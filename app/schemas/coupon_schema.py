from datetime import date, datetime
from pydantic import BaseModel, ConfigDict, Field, field_validator

class CouponTypeBase(BaseModel):
    coupon_type_name:str

class CouponTypeResponse(CouponTypeBase):
    id:int
    created_at:datetime
    model_config = ConfigDict(from_attributes=True)

class CouponBase(BaseModel):
    coupon_id:str
    coupon_type_id:int
    description:str
    count:int=Field(gt=0)
    expiry_date:date
    discount_percentage:float=Field(gt=0,lt=100)

    @field_validator("expiry_date")
    def validate_expiry_date(cls,expiry_date):
        today=date.today()
        if expiry_date<=today:
            raise ValueError("Expiry date should be after today")
        return expiry_date
    
class CouponResponse(CouponBase):
    created_at:datetime
    model_config = ConfigDict(from_attributes=True)