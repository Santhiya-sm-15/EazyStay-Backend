from sqlalchemy import Boolean, Column, Integer, String, DateTime, Table, func, ForeignKey 
from sqlalchemy.orm import relationship 
from app.core.database import Base
from app.models.coupon_model import CouponUser 

class RoleScope(Base): 
    __tablename__ = "role_scopes" 
 
    role_id = Column("role_id", Integer, ForeignKey("roles.id", ondelete="CASCADE"),primary_key=True) 
    scope_id = Column("scope_id", Integer, ForeignKey("scopes.id", ondelete="CASCADE"),primary_key=True) 

class Role(Base): 
    __tablename__ = "roles" 

    id = Column(Integer, primary_key=True, index=True, autoincrement=True) 
    role_name = Column(String(100), nullable=False) 
    created_at = Column(DateTime(timezone=True), server_default=func.now()) 
    
    users=relationship("User",back_populates="role") 
    scopes = relationship("Scope", secondary=RoleScope.__table__, back_populates="roles") 
    
class Scope(Base): 
    __tablename__ = "scopes" 
    
    id = Column(Integer, primary_key=True, index= True, autoincrement=True) 
    scope = Column(String(255), nullable=False) 
    description = Column(String(255), nullable=False) 
    created_at = Column(DateTime(timezone=True), server_default=func.now()) 
    
    roles = relationship("Role", secondary=RoleScope.__table__, back_populates="scopes") 
    
class User(Base): 
    __tablename__ = "users" 
    
    id = Column(Integer, primary_key=True, index=True, autoincrement=True) 
    name = Column(String(100), nullable=False) 
    email = Column(String(120), unique=True, nullable=False) 
    date_of_birth = Column(DateTime(timezone=True)) 
    mobile_number = Column(String(10),nullable=False) 
    password = Column(String(255), nullable=False) 
    created_at = Column(DateTime(timezone=True), server_default=func.now()) 
    updated_at = Column(DateTime(timezone=True), server_default=func.now(),onupdate=func.now()) 
    role_id = Column(Integer,ForeignKey("roles.id")) 
    status = Column(String(50),default="logout") 
    
    role = relationship("Role",uselist=False,back_populates="users") 
    refresh_tokens = relationship("RefreshToken", back_populates="user")
    bookings = relationship("Booking",uselist=True,back_populates="user")
    account_deletion_request = relationship("AccountDeletionRequest",back_populates="user")
    coupon = relationship("Coupon",secondary=CouponUser.__table__, back_populates="user")

class AccountDeletionRequest(Base):
    __tablename__ = "account_deletion_requests"

    id = Column(Integer, primary_key=True, index=True, autoincrement=True)
    user_id = Column(Integer, ForeignKey("users.id"),nullable=False)
    status = Column(String(255), nullable=False)
    requested_at = Column(DateTime(timezone=True), server_default=func.now()) 
    replied_at = Column(DateTime(timezone=True), server_default=func.now(),onupdate=func.now())

    user = relationship("User",uselist=False,back_populates="account_deletion_request")