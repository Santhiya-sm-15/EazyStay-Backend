import os
from typing import List, Literal
from fastapi import APIRouter, Depends, HTTPException, Query, UploadFile
from sqlalchemy.orm import Session
from app.auth.jwt_handler import require_scope
from app.core.dependencies import get_db
from app.crud.backup_restore_crud import createBackup, createRestore, getBackupRestore
from app.schemas.backup_restore_schema import BackupRestoreResponse, Tables

backup_restore_router = APIRouter(tags=["Backup/Restore"])

@backup_restore_router.post("/backup",response_model=BackupRestoreResponse,description="Create a backup of needed tables. Accessible only by admin.",dependencies=[Depends(require_scope(["admin:full"]))])
def create_backup(tables_list:List[Tables]=Query(...),db:Session=Depends(get_db)):
    return createBackup(tables_list,db)

@backup_restore_router.post("/restore",response_model=BackupRestoreResponse,description="Create a restore backup of needed tables. Accessible only by admin.",dependencies=[Depends(require_scope(["admin:full"]))])
def create_restore(file:UploadFile,tables_list:List[Tables]=Query(...),db:Session=Depends(get_db)):
    if not file:
        raise HTTPException(status_code=400,detail="File Upload Failed")
    ext = os.path.splitext(file.filename)[1].lower()
    if ext not in {".dump"}:
        raise HTTPException(status_code=400, detail="Invalid file type. Only DUMP files are allowed.")
    return createRestore(file.filename,tables_list,db)

@backup_restore_router.get("/backup-restore",response_model=List[BackupRestoreResponse],description="Get backup and restore logs. Accessible only by admin.",dependencies=[Depends(require_scope(["admin:full"]))])
def get_backup_restore(db:Session=Depends(get_db)):
    return getBackupRestore(db)