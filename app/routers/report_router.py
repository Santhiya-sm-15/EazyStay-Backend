from datetime import date
from typing import List, Literal, Optional
from fastapi import APIRouter, Depends, Query
from sqlalchemy.orm import Session
from app.auth.jwt_handler import require_scope
from app.core.dependencies import get_db
from app.crud.report_crud import downloadBookingsReport, downloadUsersReport

report_router = APIRouter(prefix="/reports",tags=["Reports"])

@report_router.get("/users", description="Generate and download user data as PDF",dependencies=[Depends(require_scope(["admin:full"]))])
def download_users_report(status:Optional[List[Literal["login","logout","inactive"]]]=Query(None),from_date:Optional[date]=None,to_date:Optional[date]=None,db:Session=Depends(get_db)):
    return downloadUsersReport(status,from_date,to_date,db)

@report_router.get("/bookings", description="Generate and download booking data as PDF",dependencies=[Depends(require_scope(["admin:full"]))])
def download_users_report(status:Optional[List[Literal["Ongoing","Upcoming","Cancelled","Rescheduled","Completed"]]]=Query(None),from_date:Optional[date]=None,to_date:Optional[date]=None,db:Session=Depends(get_db)):
    return downloadBookingsReport(status,from_date,to_date,db)