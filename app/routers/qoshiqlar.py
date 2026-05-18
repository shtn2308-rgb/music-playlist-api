from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from .. import auth, models, schemas
from ..database import get_db

router = APIRouter(prefix="/qoshiqlar", tags=["Qo‘shiqlar"])


@router.post("/", response_model=schemas.QoshiqJavob, summary="Qo‘shiq qo‘shish")
def qoshiq_qoshish(
    qoshiq: schemas.QoshiqYaratish,
    db: Session = Depends(get_db),
    user: models.Foydalanuvchi = Depends(auth.joriy_foydalanuvchi),
):
    yangi_qoshiq = models.Qoshiq(**qoshiq.model_dump(), egasi_id=user.id)
    db.add(yangi_qoshiq)
    db.commit()
    db.refresh(yangi_qoshiq)
    return yangi_qoshiq


@router.get("/", response_model=list[schemas.QoshiqJavob], summary="Qo‘shiqlar ro‘yxati")
def qoshiqlar_royxati(
    db: Session = Depends(get_db),
    user: models.Foydalanuvchi = Depends(auth.joriy_foydalanuvchi),
):
    return db.query(models.Qoshiq).filter(models.Qoshiq.egasi_id == user.id).all()


@router.get("/{qoshiq_id}", response_model=schemas.QoshiqJavob, summary="Bitta qo‘shiqni ko‘rish")
def qoshiq_detail(
    qoshiq_id: int,
    db: Session = Depends(get_db),
    user: models.Foydalanuvchi = Depends(auth.joriy_foydalanuvchi),
):
    qoshiq = db.query(models.Qoshiq).filter(models.Qoshiq.id == qoshiq_id, models.Qoshiq.egasi_id == user.id).first()
    if not qoshiq:
        raise HTTPException(status_code=404, detail="Qo‘shiq topilmadi")
    return qoshiq


@router.put("/{qoshiq_id}", response_model=schemas.QoshiqJavob, summary="Qo‘shiqni tahrirlash")
def qoshiq_tahrirlash(
    qoshiq_id: int,
    malumot: schemas.QoshiqYangilash,
    db: Session = Depends(get_db),
    user: models.Foydalanuvchi = Depends(auth.joriy_foydalanuvchi),
):
    qoshiq = db.query(models.Qoshiq).filter(models.Qoshiq.id == qoshiq_id, models.Qoshiq.egasi_id == user.id).first()
    if not qoshiq:
        raise HTTPException(status_code=404, detail="Qo‘shiq topilmadi")

    for key, value in malumot.model_dump(exclude_unset=True).items():
        setattr(qoshiq, key, value)

    db.commit()
    db.refresh(qoshiq)
    return qoshiq


@router.delete("/{qoshiq_id}", summary="Qo‘shiqni o‘chirish")
def qoshiq_ochirish(
    qoshiq_id: int,
    db: Session = Depends(get_db),
    user: models.Foydalanuvchi = Depends(auth.joriy_foydalanuvchi),
):
    qoshiq = db.query(models.Qoshiq).filter(models.Qoshiq.id == qoshiq_id, models.Qoshiq.egasi_id == user.id).first()
    if not qoshiq:
        raise HTTPException(status_code=404, detail="Qo‘shiq topilmadi")

    db.delete(qoshiq)
    db.commit()
    return {"xabar": "Qo‘shiq o‘chirildi"}
