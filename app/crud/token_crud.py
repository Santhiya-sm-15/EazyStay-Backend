from sqlalchemy.orm import Session
from datetime import datetime
from app.models.token_model import RefreshToken
from app.models.user_model import Role

def save_refresh_token(db: Session, user_id: int, jti: str, expires_at):
    token = RefreshToken(user_id=user_id, jti=jti, expires_at=expires_at)
    db.add(token)
    db.commit()
    db.refresh(token)
    return token

def revoke_refresh_token(db: Session, jti: str):
    token = db.query(RefreshToken).filter(RefreshToken.jti == jti).first()
    if token:
        token.is_revoked = True
        db.commit()

def is_refresh_token_revoked(db: Session, jti: str) -> bool:
    token = db.query(RefreshToken).filter(RefreshToken.jti == jti).first()
    if not token:
        return True
    if token.expires_at < datetime.utcnow():
        token.is_revoked = True
        db.commit()
        return True
    return token.is_revoked

def get_scopes_for_role(db: Session, role_id: int):
    role = db.query(Role).filter(Role.id == role_id).first()
    if not role:
        return []
    return [scope.scope for scope in role.scopes]