from datetime import datetime
from typing import Literal, Optional
from uuid import UUID
from pydantic import BaseModel, ConfigDict


class PaymentBase(BaseModel):
    booking_id:int
    payment_mode:Literal["UPI","Credit card","Debit card","Net Banking"]
    coupon_id:Optional[str]=None

class PaymentResponse(PaymentBase):
    id:UUID
    status:str
    paid_at:datetime
    model_config = ConfigDict(from_attributes=True)

class RefundResponse(BaseModel):
    id:UUID
    booking_id:int
    amount:float
    refund_at:datetime