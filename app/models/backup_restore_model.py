from sqlalchemy import ARRAY, Column, DateTime, Integer, String, func
from app.core.database import Base

class BackupRestore(Base):
    __tablename__ = "backup_restore"

    id = Column(Integer,primary_key=True,index=True,autoincrement=True)
    type = Column(String(255),nullable=False)
    tables_list = Column(ARRAY(String),nullable=False)
    file_name = Column(String(255),nullable=False)
    created_at = Column(DateTime(timezone=True), server_default=func.now()) 