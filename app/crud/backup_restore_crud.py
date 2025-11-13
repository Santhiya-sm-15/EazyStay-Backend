import os
import subprocess
from datetime import datetime
from typing import List
from fastapi import HTTPException
from sqlalchemy.orm import Session
from app.core.config import settings
from app.models.backup_restore_model import BackupRestore

# --- PostgreSQL Configuration ---
DB_USER = settings.db_user
DB_NAME = settings.db_name
DB_PASSWORD = settings.db_password
DB_HOST = settings.db_host
BACKUP_DIR = "app/backups"

os.makedirs(BACKUP_DIR, exist_ok=True)

def createBackup(tables_list:List[str], db: Session):
    try:
        # generate filename with timestamp
        timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
        filename = f"eazystay_backup_{timestamp}.dump"
        filepath = os.path.join(BACKUP_DIR, filename)

        # prepare pg_dump command
        os.environ["PGPASSWORD"] = DB_PASSWORD
        PG_PATH = r"C:\Program Files\PostgreSQL\18\bin"
        pg_dump_path = os.path.join(PG_PATH, "pg_dump.exe")
        cmd = [
            pg_dump_path,
            "-U", DB_USER,
            "-h", DB_HOST,
            "-F", "c",  # custom format for pg_restore compatibility
            "-f", filepath,
            DB_NAME,
        ]
              
        for t in tables_list:
            cmd.extend(["-t", t])

        # Run the command (after appending DB_NAME)
        subprocess.run(cmd, check=True)

        # Log the backup operation in DB
        new_backup = BackupRestore(
            type="Backup",
            tables_list=tables_list,
            file_name=filename,
            created_at=datetime.utcnow(),
        )
        db.add(new_backup)
        db.commit()
        db.refresh(new_backup)

        return new_backup

    except subprocess.CalledProcessError as e:
        raise HTTPException(status_code=500, detail=f"Backup failed: {e}")
    finally:
        os.environ.pop("PGPASSWORD", None,)

def createRestore(file_name:str,tables_list:List[str], db: Session):
    filename = file_name
    filepath = os.path.join(BACKUP_DIR, filename)
    try:
        if not os.path.exists(filepath):
            raise HTTPException(status_code=404, detail="Backup file not found")

        os.environ["PGPASSWORD"] = DB_PASSWORD
        PG_PATH = r"C:\Program Files\PostgreSQL\18\bin"
        pg_dump_path = os.path.join(PG_PATH, "pg_restore.exe")
        cmd = [
            pg_dump_path,
            "-U", DB_USER,
            "-h", DB_HOST,
            "-d", DB_NAME,
            "--data-only",
            "--disable-triggers",
            filepath,
        ]

        for t in tables_list:
            cmd.extend(["-t", t])

        subprocess.run(cmd, check=True)

        # Log restore operation in DB
        new_restore = BackupRestore(
            type="Restore",
            tables_list=tables_list,
            file_name=filename,
            created_at=datetime.utcnow(),
        )
        db.add(new_restore)
        db.commit()
        db.refresh(new_restore)

        return new_restore

    except subprocess.CalledProcessError as e:
        raise HTTPException(status_code=500, detail=f"Restore failed: {e}")
    finally:
        os.environ.pop("PGPASSWORD", None)

def getBackupRestore(db:Session):
    backup_restore=db.query(BackupRestore).all()
    if not backup_restore:
        raise HTTPException(status_code=404,detail="No backup/Restore data found")
    return backup_restore