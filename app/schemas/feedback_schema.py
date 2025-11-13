from datetime import datetime
from typing import Optional
from pydantic import BaseModel, ConfigDict, Field


class FeedbackBase(BaseModel):
    booking_id:int
    comment:str
    rating:int=Field(ge=1,le=5)

class FeedbackResponse(FeedbackBase):
    id:int
    created_at:datetime
    updated_at:datetime
    model_config = ConfigDict(from_attributes=True)

class FeedbackUpdate(BaseModel):
    booking_id:int
    comment:Optional[str]=None
    rating:Optional[int]=None