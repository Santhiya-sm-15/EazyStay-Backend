from datetime import datetime 
from enum import Enum 
from typing import List, Literal, Optional 
from fastapi import UploadFile
from pydantic import BaseModel, ConfigDict, Field 

class RoomBase(BaseModel): 
    room_type_id:int 
    price:float = Field(gt=0) 
    status:Literal["Available","Maintenance"]
    capacity:int = Field(gt=0) 
    details:Optional[str] 
    
class RoomCreate(RoomBase):
    image:UploadFile
    
class RoomResponse(RoomBase): 
    id: int 
    class Config: 
        from_attributes = True 
    image_url:str
    created_at:datetime 
    updated_at:datetime 

class RoomUpdate(BaseModel):
    room_id:int
    room_type_id:Optional[int]=None
    price:Optional[float]=None
    status:Optional[Literal["Available","Maintenance"]]=None
    capacity:Optional[int]=None
    details:Optional[str]=None

class AmenityBase(BaseModel): 
    name:str 
    description:Optional[str]=None 
    
class AmenityUpdate(BaseModel): 
    name:Optional[str]=None 
    description:Optional[str]=None 
    
class AmenityResponse(AmenityBase): 
    id:int 
    model_config = ConfigDict(from_attributes=True)
    created_at:datetime 
    updated_at:datetime 
    
class RoomTypeBase(BaseModel): 
    type_name:str 
    description:Optional[str]=None 
    
class RoomTypeUpdate(BaseModel): 
    type_name:Optional[str]=None 
    description:Optional[str]=None 
    
class RoomTypeResponse(RoomTypeBase): 
    id:int 
    model_config = ConfigDict(from_attributes=True)
    created_at:datetime 
    updated_at:datetime 
    
class RoomsData(BaseModel): 
    room_id:int 
    room_type:str = Field(...,alias="type_name") 
    price:float 
    capacity:int 
    amenities:List[str] 
    details:str 
    status:str