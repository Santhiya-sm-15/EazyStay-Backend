from typing import List, Union
import uuid
from jose import JWTError, jwt 
from datetime import datetime, timedelta 
from fastapi import HTTPException, Depends, Request, status
from fastapi.security import OAuth2PasswordBearer
from app.core.dependencies import get_db 
from sqlalchemy.orm import Session
from app.core.config import settings
from app.models.user_model import User

ACCESS_SECRET_KEY = settings.access_secret_key
REFRESH_SECRET_KEY = settings.refresh_secret_key
ALGORITHM = settings.algorithm
ACCESS_TOKEN_EXPIRE_MINUTES = settings.access_token_expire_minutes 
REFRESH_TOKEN_EXPIRE_DAYS = settings.refresh_token_expire_days

oauth_scheme = OAuth2PasswordBearer(tokenUrl="/users/login")

# Create Access Token 
def create_access_token(data: dict, scopes: List[str]):
    to_encode = data.copy()
    expire = datetime.utcnow() + timedelta(minutes=ACCESS_TOKEN_EXPIRE_MINUTES)
    jti = str(uuid.uuid4())  # Unique token ID
    to_encode.update({
        "exp": expire,
        "type": "access",
        "scopes": scopes,
        "jti": jti
    })
    token = jwt.encode(to_encode, ACCESS_SECRET_KEY, algorithm=ALGORITHM)
    return token, jti, expire

# Create Refresh Token 
def create_refresh_token(data: dict):
    to_encode = data.copy()
    expire = datetime.utcnow() + timedelta(days=REFRESH_TOKEN_EXPIRE_DAYS)
    jti = str(uuid.uuid4())
    to_encode.update({
        "exp": expire,
        "type": "refresh",
        "jti": jti
    })
    token = jwt.encode(to_encode, REFRESH_SECRET_KEY, algorithm=ALGORITHM)
    return token, jti, expire

# Verify Access Token 
def verify_access_token(token: str): 
    try: 
        payload = jwt.decode(token, ACCESS_SECRET_KEY, algorithms=[ALGORITHM]) 
        if payload.get("type") != "access": 
            return None 
        return payload 
    except JWTError: 
        return None 
    
# Verify Refresh Token 
def verify_refresh_token(token: str): 
    try: 
        payload = jwt.decode(token, REFRESH_SECRET_KEY, algorithms=[ALGORITHM]) 
        if payload.get("type") != "refresh": 
            return None 
        return payload 
    except JWTError: 
        return None

def require_scope(required_scopes: List[str]):
    def wrapper(current=Depends(get_current_user)):
        user_scopes = current.get("scopes", [])
        # Check if user has any of the required scopes
        if not any(scope in user_scopes for scope in required_scopes):
            raise HTTPException(status_code=status.HTTP_403_FORBIDDEN,detail="Insufficient scope.")
        return current
    return wrapper

def get_current_user(request: Request,token: str = Depends(oauth_scheme),db: Session = Depends(get_db)):
    if not token:
        token = request.cookies.get("access_token")
    if not token:
        raise HTTPException(status_code=401, detail="Missing access token")

    payload = verify_access_token(token)
    if not payload:
        raise HTTPException(status_code=401, detail="Invalid or expired token")

    user_id = payload.get("id")
    email = payload.get("sub")
    role_id = payload.get("role_id")
    scopes = payload.get("scopes", [])

    if not user_id or not email:
        raise HTTPException(status_code=401, detail="Invalid token payload")

    user = db.query(User).filter(User.id == user_id, User.status != "inactive").first()
    if not user:
        raise HTTPException(status_code=404, detail="User not found or inactive")

    return {
        "id": user.id,
        "scopes": scopes,
        "role_id": role_id,
        "email": email,
    }