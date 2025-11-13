from typing import List
from fastapi import HTTPException, Request
from fastapi.security import OAuth2PasswordRequestForm 
from sqlalchemy.orm import Session 
from app.auth.hashing import hash_data, verify_data 
from app.crud.token_crud import get_scopes_for_role, revoke_refresh_token, save_refresh_token 
from app.models.user_model import AccountDeletionRequest, Scope, User, Role, RoleScope 
from app.schemas.user_schema import ScopeCreate, UserCreate, UserUpdate 
from app.auth.jwt_handler import create_access_token, create_refresh_token, verify_refresh_token 
from fastapi.responses import JSONResponse

def accountSignup(user:UserCreate,db:Session): 
    # Check if email exists 
    existing_user = db.query(User).filter(User.email == user.email).first() 
    if existing_user: 
        raise HTTPException(status_code=400, detail="Email already registered") 
    new_user = User( 
        name=user.name, 
        email=user.email, 
        password=hash_data(user.password), 
        date_of_birth=user.date_of_birth, 
        mobile_number=user.mobile_number, 
        role_id=1, 
        status="logout" 
    ) 
    db.add(new_user) 
    db.commit() 
    db.refresh(new_user) 
    return new_user 

def createUser(role_id:int,user:UserCreate,db:Session): 
    # Check if email exists 
    existing_user = db.query(User).filter(User.email == user.email).first() 
    if existing_user: 
        raise HTTPException(status_code=400, detail="Email already registered") 
    new_user = User( 
        name=user.name, 
        email=user.email, 
        password=hash_data(user.password), 
        date_of_birth=user.date_of_birth, 
        mobile_number=user.mobile_number, 
        role_id=role_id, 
        status="logout" 
    ) 
    db.add(new_user) 
    db.commit() 
    db.refresh(new_user) 
    return new_user 

def getAllUsers(db:Session): 
    users = db.query(User).all() 
    if not users: 
        raise HTTPException(status_code=404,detail="No Users not found") 
    return users 

def getUserById(user_id:int,db:Session): 
    user = db.query(User).where(User.id == user_id).first() 
    if not user: 
        raise HTTPException(status_code=404,detail="User not found") 
    return user 

def accountLogin(request: OAuth2PasswordRequestForm, db: Session): 
    user = db.query(User).filter(User.email == request.username,User.status != "inactive").first() 
    if not user or not verify_data(request.password, user.password): 
        raise HTTPException(status_code=401, detail="Invalid credentials") 
    data = {"sub": user.email, "id": user.id, "role_id": user.role_id} 
    scopes = get_scopes_for_role(db, user.role_id) 
    access_token, _, _ = create_access_token(data,scopes) 
    refresh_token, refresh_jti, refresh_expire = create_refresh_token(data) 
    save_refresh_token(db, user.id, refresh_jti, refresh_expire) 
    user.status = "login" 
    db.commit() 
    response = JSONResponse({ "message": "Login successful", "access_token": access_token, "refresh_token": refresh_token,"token_type":"bearer" }) 
    response.set_cookie(key="access_token", value=access_token, httponly=True, samesite="lax", secure=True) 
    response.set_cookie(key="refresh_token", value=refresh_token, httponly=True, samesite="lax", secure=True) 
    return response 

def accountLogout(user_id: int, request: Request, db: Session): 
    refresh_token = request.cookies.get("refresh_token") 
    if not refresh_token: 
        raise HTTPException(status_code=400, detail="No refresh token found") 
    payload = verify_refresh_token(refresh_token) 
    revoke_refresh_token(db, payload["jti"]) 
    user = db.query(User).filter(User.id == user_id).first() 
    if user: 
        user.status = "logout" 
        db.commit() 
    response = JSONResponse({"message": "User logged out successfully"}) 
    response.delete_cookie("refresh_token") 
    return response 

def updateUser(user_id:int,user_details:UserUpdate,db:Session): 
    user = db.query(User).filter(User.id==user_id).first()
    if not user: 
        raise HTTPException(status_code=404,detail="User not found") 
    if user_details.name: 
        user.name=user_details.name 
    if user_details.email: 
        user.email=user_details.email 
    if user_details.date_of_birth: 
        user.date_of_birth=user_details.date_of_birth 
    if user_details.mobile_number: 
        user.mobile_number=user_details.mobile_number 
    db.commit() 
    db.refresh(user) 
    return user 

def resetPassword(email:str,password:str,db:Session): 
    user = db.query(User).filter(User.email==email).first() 
    if not user: 
        raise HTTPException(status_code=404,detail="User not found") 
    user.password = hash_data(password) 
    db.commit() 
    db.refresh(user) 
    return {"message":"Password changed successfully"} 

def searchUsers(column: str,value: str,db: Session): 
    column_map = { "name": User.name, "email": User.email, "mobile_number": User.mobile_number, "status": User.status, "role": Role.role_name } 
    col = column_map[column] 
    query = db.query(User).join(Role, User.role_id == Role.id, isouter=True) 
    results = query.filter(col.ilike(f"%{value}%")).all() 
    if not results: 
        raise HTTPException(status_code=404, detail="No matching users found")
    return results

def accountDeletionRequest(user_id:int,db:Session):
    user=db.query(User).filter(User.id==user_id,User.status!="inactive").first()
    if not user:
        raise HTTPException(status_code=404,detail="User not found")
    existing_request = db.query(AccountDeletionRequest).filter(AccountDeletionRequest.user_id==user_id,AccountDeletionRequest.status!="Pending").first()
    if existing_request:
        raise HTTPException(status_code=409,detail="Request must be submitted only once. Wait until processing.")
    request=AccountDeletionRequest(user_id=user_id,status="Pending")
    db.add(request)
    db.commit()
    db.refresh(request)
    return request

def replyAccountDeletionRequest(request_id:int,status:str,db:Session):
    existing_request = db.query(AccountDeletionRequest).filter(AccountDeletionRequest.id==request_id,AccountDeletionRequest.status=="Pending").first()
    if not existing_request:
        raise HTTPException(status_code=404,detail="Request not found or Already replied")
    existing_request.status=status
    if status=="Accept":
        existing_request.user.status="inactive"
    db.commit()
    db.refresh(existing_request)
    return existing_request

def getAccountDeletionRequest(db:Session):
    request=db.query(AccountDeletionRequest).all()
    if not request:
        raise HTTPException(status_code=404,detail="No deletion request found")
    return request

def createRole(role_name:str,scopes:List[int],db:Session): 
    existing_role = db.query(Role).filter(Role.role_name==role_name).first() 
    if existing_role: 
        raise HTTPException(status_code=400, detail="Role already created") 
    selected_scopes = db.query(Scope).filter(Scope.id.in_(scopes)).all() 
    new_role = Role(role_name=role_name,scopes=selected_scopes) 
    db.add(new_role) 
    db.commit() 
    db.refresh(new_role) 
    return new_role 

def getAllRoles(db:Session): 
    roles = db.query(Role).all() 
    if not roles: 
        raise HTTPException(status_code=404,detail="User role not found") 
    return roles 

def deleteRole(role_id:int,db:Session): 
    role = db.query(Role).filter(Role.id==role_id).first() 
    if not role: 
        raise HTTPException(status_code=404,detail="User role not found") 
    db.delete(role) 
    db.commit() 
    return {"message":"User role deleted successfully"} 

def addScope(scope:ScopeCreate,db:Session): 
    result = db.query(Scope).filter(Scope.scope==scope.scope).first() 
    if result: 
        raise HTTPException(status_code=403,detail="Scope already added") 
    new_scope = Scope(scope=scope.scope,description=scope.description) 
    db.add(new_scope) 
    db.commit() 
    db.refresh(new_scope) 
    return new_scope 

def deleteScope(scope_id:int,db:Session): 
    scope = db.query(Scope).filter(Scope.id==scope_id).first() 
    if not scope: 
        raise HTTPException(status_code=404,detail="Scope not found") 
    db.delete(scope) 
    db.commit() 
    return {"message":"Scope deleted successfully"} 

def getAllScopes(db:Session): 
    scopes = db.query(Scope).all() 
    if not scopes: 
        raise HTTPException(status_code=404,detail="Scope not found") 
    return scopes 

def addScopeToRole(role_id:int,scope_id:int,db:Session): 
    role_scope = db.query(RoleScope).filter(RoleScope.role_id==role_id,RoleScope.scope_id==scope_id).first() 
    if role_scope: 
        raise HTTPException(status_code=403,detail="Scope for this role is already added") 
    new_role_scope = RoleScope(role_id=role_id,scope_id=scope_id) 
    db.add(new_role_scope) 
    db.commit() 
    db.refresh(new_role_scope) 
    return new_role_scope

def removeScopeFromRole(role_id:int,scope_id:int,db:Session): 
    role_scope = db.query(RoleScope).filter(RoleScope.role_id==role_id,RoleScope.scope_id==scope_id).first() 
    if not role_scope: 
        raise HTTPException(status_code=404,detail="Scope for this role is not found") 
    db.delete(role_scope)
    db.commit()  
    return {"message":f"Scope {scope_id} for this role {role_id} is deleted successfully"}