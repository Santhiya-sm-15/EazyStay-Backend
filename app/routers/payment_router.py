from typing import List
from fastapi import APIRouter, BackgroundTasks, Depends, Request, Response
from sqlalchemy.orm import Session
from app.auth.jwt_handler import get_current_user, require_scope
from app.crud.payment_crud import getAllRefunds, makePayment
from app.core.dependencies import get_db
from app.schemas.payment_schema import PaymentBase, PaymentResponse, RefundResponse

payment_router = APIRouter(prefix="/payments",tags=["Payments"])

@payment_router.post("/pay",response_model=PaymentResponse,description="Make payment for bookings",dependencies=[Depends(require_scope(["payment:write"]))])
def make_payment(request:Request,response:Response,background_tasks: BackgroundTasks,params:PaymentBase=Depends(),db:Session=Depends(get_db),payload=Depends(get_current_user)):
    booking_id=params.booking_id
    payment_mode=params.payment_mode
    coupon_id=params.coupon_id
    return makePayment(payload["id"],booking_id,payment_mode,coupon_id,db,request,response,background_tasks)

@payment_router.get("/refund",response_model=List[RefundResponse],description="Get all refund transactions. Accessible only by admin.",dependencies=[Depends(require_scope(["admin:full"]))])
def get_all_refunds(db:Session=Depends(get_db)):
    return getAllRefunds(db)