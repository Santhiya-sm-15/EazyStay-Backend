from sqlalchemy import Column, Integer, String, Date, Float, ForeignKey, func
from sqlalchemy.dialects.postgresql import UUID
from sqlalchemy.orm import relationship
from app.core.database import Base

class CouponUser(Base):
    __tablename__ = "coupon_users"

    coupon_id = Column(String(50), ForeignKey("coupons.coupon_id"), primary_key=True)
    user_id = Column(Integer, ForeignKey("users.id"), primary_key=True)
    used_date = Column(Date, server_default=func.now())

class CouponType(Base):
    __tablename__ = "coupon_types"

    id = Column(Integer, primary_key=True, index=True, autoincrement=True)
    coupon_type_name = Column(String(50), nullable=False)
    created_at = Column(Date, server_default=func.now())

    coupons = relationship("Coupon", back_populates="coupon_type")

class Coupon(Base):
    __tablename__ = "coupons"

    coupon_id = Column(String(50), primary_key=True, index=True)
    coupon_type_id = Column(Integer, ForeignKey("coupon_types.id"), nullable=False)
    description = Column(String(50), nullable=False)
    count = Column(Integer,nullable=False)
    expiry_date = Column(Date, nullable=True)
    discount_percentage = Column(Float, nullable=False)
    created_at = Column(Date, server_default=func.now())

    coupon_type = relationship("CouponType", back_populates="coupons")
    user = relationship("User",secondary=CouponUser.__table__, back_populates="coupon")