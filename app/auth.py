from datetime import datetime, timedelta, timezone
import hashlib
import hmac
import secrets
from fastapi import Depends, HTTPException, status
from fastapi.security import OAuth2PasswordBearer
from jose import JWTError, jwt
from sqlalchemy.orm import Session
from .database import get_db
from . import models
from .config import settings

# Login token olinadigan endpoint
oauth2_scheme = OAuth2PasswordBearer(tokenUrl="/auth/login")


def parolni_hash_qilish(password: str) -> str:
    """
    Oddiy va stabil parol hash qilish.
    Imtihon loyihasi uchun tashqi bcrypt muammolarini bermaydi.
    """
    salt = secrets.token_hex(16)
    hashed = hashlib.sha256((salt + password).encode("utf-8")).hexdigest()
    return f"{salt}${hashed}"


def parolni_tekshirish(password: str, hashed_password: str) -> bool:
    try:
        salt, hashed = hashed_password.split("$", 1)
        yangi_hash = hashlib.sha256((salt + password).encode("utf-8")).hexdigest()
        return hmac.compare_digest(yangi_hash, hashed)
    except Exception:
        return False


def token_yaratish(data: dict) -> str:
    to_encode = data.copy()
    expire = datetime.now(timezone.utc) + timedelta(minutes=settings.ACCESS_TOKEN_EXPIRE_MINUTES)
    to_encode.update({"exp": expire})
    return jwt.encode(to_encode, settings.SECRET_KEY, algorithm=settings.ALGORITHM)


def joriy_foydalanuvchi(
    token: str = Depends(oauth2_scheme),
    db: Session = Depends(get_db),
):
    credentials_exception = HTTPException(
        status_code=status.HTTP_401_UNAUTHORIZED,
        detail="Token noto‘g‘ri yoki muddati tugagan",
        headers={"WWW-Authenticate": "Bearer"},
    )
    try:
        payload = jwt.decode(token, settings.SECRET_KEY, algorithms=[settings.ALGORITHM])
        username: str | None = payload.get("sub")
        if username is None:
            raise credentials_exception
    except JWTError:
        raise credentials_exception

    user = db.query(models.Foydalanuvchi).filter(models.Foydalanuvchi.username == username).first()
    if user is None:
        raise credentials_exception
    return user
