from typing import List, Literal 
from fastapi import APIRouter, Depends, HTTPException, Query, Request, status 
from fastapi.security import OAuth2PasswordRequestForm 
from pydantic import ValidationError
from sqlalchemy.orm import Session 
from app.core.dependencies import get_db 
from app.schemas.user_schema import PasswordReset, ScopeCreate, ScopeResponse, UserCreate, UserResponse, RoleResponse, UserUpdate 
from app.crud.user_crud import accountDeletionRequest, accountSignup, addScope, addScopeToRole, createRole, deleteRole, deleteScope, getAccountDeletionRequest, getAllRoles, getAllScopes, getUserById, removeScopeFromRole, replyAccountDeletionRequest, resetPassword, createUser, getAllUsers, accountLogin, accountLogout, searchUsers, updateUser 
from app.auth.jwt_handler import get_current_user, require_scope 

user_router = APIRouter(prefix="/users", tags=["Users"]) 
role_router = APIRouter(tags=["Roles/Scopes"]) 

@user_router.post("/signup", response_model=UserResponse, status_code=status.HTTP_201_CREATED,description="Allows a guest user to sign up and create an account.") 
def signup(user: UserCreate,db:Session=Depends(get_db)): 
    try:
        return accountSignup(user,db) 
    except Exception as e:
        raise HTTPException(status_code=400,detail=str(e))

@user_router.post("/create-user",response_model=UserResponse,description="Allows an Admin to manually create a new user account.",dependencies=[Depends(require_scope(["admin:full"]))]) 
def create_user(role_id:int,user:UserCreate,db:Session=Depends(get_db)): 
    try:
        return createUser(role_id,user,db) 
    except Exception as e:
        raise HTTPException(status_code=400,detail=str(e))

@user_router.get("/", response_model=List[UserResponse],description="Retrieve a list of all registered users. Accessible only by Admins.",dependencies=[Depends(require_scope(["admin:full"]))]) 
def get_all_users(db:Session=Depends(get_db)): 
    try:
        return getAllUsers(db) 
    except Exception as e:
        raise HTTPException(status_code=400,detail=str(e))

@user_router.get("/search",description="Search users based on name, email, mobile number, role, or status. Accessible only by Admins.",dependencies=[Depends(require_scope(["admin:full"]))]) 
def search_users(column: str = Query(...,description="Select column to search",enum=["name", "email", "mobile_number", "status","role"]), value: str = Query(..., description="Enter value to search for"),db: Session = Depends(get_db)): 
    try:
        return searchUsers(column,value,db) 
    except Exception as e:
        raise HTTPException(status_code=400,detail=str(e))

@user_router.get("/profile",response_model=UserResponse,description="Retrieve the profile details of a specific user. A user can view only their own profile.") 
def profile(db:Session=Depends(get_db),payload = Depends(get_current_user)): 
    try:
        return getUserById(payload["id"],db) 
    except Exception as e:
        raise HTTPException(status_code=400,detail=str(e))

@user_router.post("/login",description="Authenticates a user using email and password.") 
def login(user:OAuth2PasswordRequestForm=Depends(),db:Session=Depends(get_db)): 
    return accountLogin(user,db) 

@user_router.post("/logout",description="Logout the currently logged-in user.") 
def logout(request: Request, db:Session=Depends(get_db), payload=Depends(get_current_user)): 
    return accountLogout(payload["id"],request,db) 

@user_router.put("/reset-password",description="Allows a user to reset their password after login.") 
def reset_password(params:PasswordReset,db:Session=Depends(get_db)): 
    try:
        email=params.email
        password=params.password
        return resetPassword(email,password,db) 
    except Exception as e:
        raise HTTPException(status_code=400,detail=str(e))

@user_router.put("/update-profile",response_model=UserResponse,description="Update the details of your own user account.") 
def update_user(user_details:UserUpdate,db:Session=Depends(get_db),payload = Depends(get_current_user)): 
    return updateUser(payload["id"],user_details,db) 

@user_router.post("/account-delete-request",description="User can send account deletion request to admin.")
def account_deletion_request(db:Session=Depends(get_db),payload=Depends(get_current_user)):
    if payload["role_id"]!=1:
        raise HTTPException(status_code=403,detail="Only user can request account deletion")
    return accountDeletionRequest(payload["id"],db)

@user_router.delete("/{request_id}",description="Deactivate a user account based on request. Accessible only by Admins.",dependencies=[Depends(require_scope(["admin:full"]))]) 
def reply_account_deletion_request(request_id:int,status:Literal["Accept","Reject"],db:Session=Depends(get_db)): 
    return replyAccountDeletionRequest(request_id,status,db) 

@user_router.get("/account-deletion-requests",description="Get all account deletion request. Accessible only by admin.",dependencies=[Depends(require_scope(["admin:full"]))])
def get_account_deletion_request(db:Session=Depends(get_db)):
    return getAccountDeletionRequest(db)

@role_router.post("/roles/create",response_model=RoleResponse,description="Create a new user role. Accessible only by Admins.",dependencies=[Depends(require_scope(["admin:full"]))]) 
def add_role(role_name:str,scopes:List[int]=Query(...),db:Session=Depends(get_db)): 
    return createRole(role_name,scopes,db) 

@role_router.get("/roles/", response_model=List[RoleResponse],description="Retrieve all available user roles. Accessible only by Admins.",dependencies=[Depends(require_scope(["admin:full"]))]) 
def get_all_roles(db:Session=Depends(get_db)): 
    return getAllRoles(db) 

@role_router.delete("/roles/{role_id}",description="Delete a user role. Accessible only by Admins.",dependencies=[Depends(require_scope(["admin:full"]))]) 
def delete_role(role_id:int,db:Session=Depends(get_db)): 
    return deleteRole(role_id,db) 

@role_router.post("/scopes/create",description="Create a new scope. Accessible only to Admins.",response_model=ScopeResponse,dependencies=[Depends(require_scope(["admin:full"]))]) 
def create_scope(scope:ScopeCreate=Depends(),db:Session=Depends(get_db)): 
    return addScope(scope,db) 

@role_router.get("/scopes/",description="Retrieve all available scopes",response_model=List[ScopeResponse],dependencies=[Depends(require_scope(["admin:full"]))]) 
def get_all_scopes(db:Session=Depends(get_db)): 
    return getAllScopes(db) 

@role_router.delete("/scopes/{scope_id}",description="Delete a scope. Accessible to admin only",dependencies=[Depends(require_scope(["admin:full"]))]) 
def delete_scope(scope_id:int,db:Session=Depends(get_db)): 
    return deleteScope(scope_id,db) 

@role_router.post("/role/{role_id}/scope/{scope_id}",description="Scope is added to particular role. Accessible to admin only",dependencies=[Depends(require_scope(["admin:full"]))]) 
def add_scope_to_role(role_id:int,scope_id:int,db:Session=Depends(get_db)): 
    return addScopeToRole(role_id,scope_id,db)

@role_router.delete("/role/{role_id}/scope/{scope_id}",description="Scope is removed from particular role. Accessible to admin only",dependencies=[Depends(require_scope(["admin:full"]))]) 
def remove_scope_to_role(role_id:int,scope_id:int,db:Session=Depends(get_db)): 
    return removeScopeFromRole(role_id,scope_id,db)