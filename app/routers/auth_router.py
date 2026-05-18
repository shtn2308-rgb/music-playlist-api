from fastapi import APIRouter, Depends, HTTPException, status
from fastapi.security import OAuth2PasswordRequestForm
from sqlalchemy.orm import Session
from .. import auth, models, schemas
from ..database import get_db

router = APIRouter(prefix="/auth", tags=["Auth — ro‘yxatdan o‘tish va login"])


@router.post("/register", response_model=schemas.FoydalanuvchiJavob, summary="Ro‘yxatdan o‘tish")
def royxatdan_otish(user: schemas.FoydalanuvchiYaratish, db: Session = Depends(get_db)):
    mavjud_username = db.query(models.Foydalanuvchi).filter(models.Foydalanuvchi.username == user.username).first()
    if mavjud_username:
        raise HTTPException(status_code=400, detail="Bu username band")

    mavjud_email = db.query(models.Foydalanuvchi).filter(models.Foydalanuvchi.email == user.email).first()
    if mavjud_email:
        raise HTTPException(status_code=400, detail="Bu email band")

    yangi_user = models.Foydalanuvchi(
        username=user.username,
        email=user.email,
        hashed_password=auth.parolni_hash_qilish(user.password),
    )
    db.add(yangi_user)
    db.commit()
    db.refresh(yangi_user)
    return yangi_user


@router.post("/login", response_model=schemas.TokenJavob, summary="Login qilish")
def login(form_data: OAuth2PasswordRequestForm = Depends(), db: Session = Depends(get_db)):
    user = db.query(models.Foydalanuvchi).filter(models.Foydalanuvchi.username == form_data.username).first()
    if not user or not auth.parolni_tekshirish(form_data.password, user.hashed_password):
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Username yoki parol noto‘g‘ri",
            headers={"WWW-Authenticate": "Bearer"},
        )

    token = auth.token_yaratish({"sub": user.username})
    return {"access_token": token, "token_type": "bearer"}
