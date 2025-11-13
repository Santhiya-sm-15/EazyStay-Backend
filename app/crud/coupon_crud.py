from datetime import date
from fastapi import HTTPException
from sqlalchemy import func, not_
from app.models.coupon_model import Coupon, CouponType, CouponUser
from app.schemas.coupon_schema import CouponBase, CouponTypeBase
from sqlalchemy.orm import Session

def createCoupon(coupon:CouponBase,db:Session):
    existing_coupon=db.query(Coupon).filter(Coupon.coupon_id==coupon.coupon_id).first()
    if existing_coupon:
        raise HTTPException(status_code=403,detail="Coupon already added")
    new_coupon=Coupon(
        coupon_id=coupon.coupon_id,
        coupon_type_id=coupon.coupon_type_id,
        description=coupon.description,
        count=coupon.count,
        expiry_date=coupon.expiry_date,
        discount_percentage=coupon.discount_percentage
    )
    db.add(new_coupon)
    db.commit()
    db.refresh(new_coupon)
    return new_coupon

def getAllCoupons(db:Session):
    coupons=db.query(Coupon).all()
    if not coupons:
        raise HTTPException(status_code=404,detail="No coupons found")
    coupons_list=[]
    for coupon in coupons:
        coupons_list.append({
            "coupon_id":coupon.coupon_id,
            "coupon_type_id":coupon.coupon_type_id,
            "description":coupon.description,
            "count":coupon.count,
            "expiry_date":coupon.expiry_date,
            "discount_percentage":coupon.discount_percentage,
            "created_at":coupon.created_at
        })
    return coupons_list

def getCouponById(coupon_id:str,db:Session):
    coupon=db.query(Coupon).filter(Coupon.coupon_id==coupon_id).first()
    if not coupon:
        raise HTTPException(status_code=404,detail="Coupon not found")
    return {
        "coupon_id":coupon.coupon_id,
        "coupon_type_id":coupon.coupon_type_id,
        "description":coupon.description,
        "count":coupon.count,
        "expiry_date":coupon.expiry_date,
        "discount_percentage":coupon.discount_percentage,
        "created_at":coupon.created_at
    }

def deleteCoupon(coupon_id:str,db:Session):
    coupon=db.query(Coupon).filter(Coupon.coupon_id==coupon_id).first()
    if not coupon:
        raise HTTPException(status_code=404,detail="Coupon not found")
    db.delete(coupon)    
    db.commit()
    return {"message":"Coupon deleted successfully"}

def createCouponType(coupon_type:CouponTypeBase,db:Session):
    existing_coupon_type=db.query(CouponType).filter(CouponType.coupon_type_name==coupon_type.coupon_type_name).first()
    if existing_coupon_type:
        raise HTTPException(status_code=403,detail="Coupon Type already added")
    new_coupon_type=CouponType(
        coupon_type_name=coupon_type.coupon_type_name
    )
    db.add(new_coupon_type)
    db.commit()
    db.refresh(new_coupon_type)
    return new_coupon_type

def getAllCouponTypes(db:Session):
    coupon_types=db.query(CouponType).all()
    if not coupon_types:
        raise HTTPException(status_code=404,detail="Coupon Type not found")
    return coupon_types

def getCouponTypeById(coupon_id:int,db:Session):
    coupon_type=db.query(CouponType).filter(CouponType.id==coupon_id).first()
    if not coupon_type:
        raise HTTPException(status_code=404,detail="No coupon type found")
    return coupon_type

def deleteCouponType(coupon_id:int,db:Session):
    coupon_type=db.query(CouponType).filter(CouponType.id==coupon_id).first()
    if not coupon_type:
        raise HTTPException(status_code=404,detail="No coupon type found")
    
    db.delete(coupon_type)
    db.commit()
    return {"message":"Coupon Type deleted successfully"}

def getApplicableCoupons(user_id:int,db:Session):
    today = date.today()
    #fetching used coupons from coupon user
    subquery= db.query(CouponUser.coupon_id,func.count().label('used_count')).group_by(CouponUser.coupon_id).all()
    used_coupons={coupon.coupon_id:coupon.used_count for coupon in subquery}
    #filtering available coupons checking expiry date
    coupons=db.query(Coupon).filter(Coupon.expiry_date>today).all()
    applicable_coupons=[]
    for coupon in coupons:
        total_used=used_coupons.get(coupon.coupon_id,0)
        if total_used<coupon.count:
            used=db.query(CouponUser).filter(CouponUser.user_id==user_id,CouponUser.coupon_id==coupon.coupon_id).first()
            if not used:
                applicable_coupons.append(coupon)
    return applicable_coupons