from typing import List
from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
from app.auth.jwt_handler import get_current_user, require_scope
from app.crud.coupon_crud import createCoupon, createCouponType, deleteCoupon, deleteCouponType, getAllCouponTypes, getAllCoupons, getApplicableCoupons, getCouponById, getCouponTypeById
from app.core.dependencies import get_db
from app.schemas.coupon_schema import CouponBase, CouponResponse, CouponTypeBase, CouponTypeResponse

coupon_router=APIRouter(prefix="/coupons",tags=["Coupon/Coupon-type"])
coupon_type_router=APIRouter(prefix="/coupon-type",tags=["Coupon/Coupon-type"])

@coupon_router.post("/create",response_model=CouponResponse,description="Create new coupons. Only accessible by admins.",dependencies=[Depends(require_scope(["admin:full"]))])
def create_coupon(coupon:CouponBase=Depends(),db:Session=Depends(get_db)):
    return createCoupon(coupon,db)

@coupon_router.get("/",response_model=List[CouponResponse],description="Get all coupons.")
def get_all_coupons(db:Session=Depends(get_db),payload=Depends(get_current_user)):
    return getAllCoupons(db)

@coupon_router.get("/applicable-coupons",response_model=List[CouponResponse],description="Get all applicable coupons.")
def get_applicable_coupons(db:Session=Depends(get_db),payload=Depends(get_current_user)):
    return getApplicableCoupons(payload["id"],db)

@coupon_router.get("/{coupon_id}",response_model=CouponResponse,description="Get coupon by id.")
def get_coupon_by_id(coupon_id:str,db:Session=Depends(get_db),payload=Depends(get_current_user)):
    return getCouponById(coupon_id,db)

@coupon_router.delete("/{coupon_id}",description="Delete coupon by id",dependencies=[Depends(require_scope(["admin:full"]))])
def delete_coupon(coupon_id:str,db:Session=Depends(get_db)):
    return deleteCoupon(coupon_id,db)

@coupon_type_router.post("/create",response_model=CouponTypeResponse,description="Create a coupon type. Accessible only by admin",dependencies=[Depends(require_scope(["admin:full"]))])
def create_coupon_type(coupon_type:CouponTypeBase=Depends(),db:Session=Depends(get_db)):
    return createCouponType(coupon_type,db)

@coupon_type_router.get("/",response_model=List[CouponTypeResponse],description="Get all coupon types")
def get_all_coupons_type(db:Session=Depends(get_db)):
    return getAllCouponTypes(db)

@coupon_type_router.get("/{coupon_type_id}",response_model=CouponTypeResponse,description="Get coupon type by id. Accessible only to admin.")
def get_coupon_type_by_id(coupon_type_id:int,db:Session=Depends(get_db)):
    return getCouponTypeById(coupon_type_id,db)

@coupon_type_router.delete("/{coupon_type_id}",description="Delete a coupon type. Accessible only to admins.",dependencies=[Depends(require_scope(["admin:full"]))])
def delete_coupon_type(coupon_type_id:int,db:Session=Depends(get_db)):
    return deleteCouponType(coupon_type_id,db)