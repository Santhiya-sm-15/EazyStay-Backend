from datetime import datetime
from enum import Enum
from typing import List
from pydantic import BaseModel

class Tables(str,Enum):
    Users="users"
    Rooms="rooms"
    Bookings="bookings"
    Payments="payments"
    
class BackupRestoreResponse(BaseModel):
    id:int
    type:str
    tables_list:List[str]
    file_name:str
    created_at:datetime