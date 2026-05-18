from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from .. import auth, models, schemas
from ..database import get_db

router = APIRouter(prefix="/playlistlar", tags=["Playlistlar"])


@router.post("/", response_model=schemas.PlaylistJavob, summary="Playlist yaratish")
def playlist_yaratish(
    playlist: schemas.PlaylistYaratish,
    db: Session = Depends(get_db),
    user: models.Foydalanuvchi = Depends(auth.joriy_foydalanuvchi),
):
    yangi_playlist = models.Playlist(nomi=playlist.nomi, egasi_id=user.id)
    db.add(yangi_playlist)
    db.commit()
    db.refresh(yangi_playlist)
    return yangi_playlist


@router.get("/", response_model=list[schemas.PlaylistJavob], summary="Playlistlar ro‘yxati")
def playlistlar_royxati(
    db: Session = Depends(get_db),
    user: models.Foydalanuvchi = Depends(auth.joriy_foydalanuvchi),
):
    return db.query(models.Playlist).filter(models.Playlist.egasi_id == user.id).all()


@router.get("/{playlist_id}", response_model=schemas.PlaylistJavob, summary="Playlist detail ichida qo‘shiqlar")
def playlist_detail(
    playlist_id: int,
    db: Session = Depends(get_db),
    user: models.Foydalanuvchi = Depends(auth.joriy_foydalanuvchi),
):
    playlist = db.query(models.Playlist).filter(models.Playlist.id == playlist_id, models.Playlist.egasi_id == user.id).first()
    if not playlist:
        raise HTTPException(status_code=404, detail="Playlist topilmadi")
    return playlist


@router.post("/{playlist_id}/qoshiq-qoshish/{qoshiq_id}", response_model=schemas.PlaylistJavob, summary="Playlistga qo‘shiq qo‘shish")
def playlistga_qoshiq_qoshish(
    playlist_id: int,
    qoshiq_id: int,
    db: Session = Depends(get_db),
    user: models.Foydalanuvchi = Depends(auth.joriy_foydalanuvchi),
):
    playlist = db.query(models.Playlist).filter(models.Playlist.id == playlist_id, models.Playlist.egasi_id == user.id).first()
    if not playlist:
        raise HTTPException(status_code=404, detail="Playlist topilmadi")

    qoshiq = db.query(models.Qoshiq).filter(models.Qoshiq.id == qoshiq_id, models.Qoshiq.egasi_id == user.id).first()
    if not qoshiq:
        raise HTTPException(status_code=404, detail="Qo‘shiq topilmadi")

    if qoshiq not in playlist.qoshiqlar:
        playlist.qoshiqlar.append(qoshiq)
        db.commit()
        db.refresh(playlist)

    return playlist


@router.get("/{playlist_id}/davomiylik", response_model=schemas.DavomiylikJavob, summary="Umumiy davomiylik hisoblash")
def playlist_davomiylik(
    playlist_id: int,
    db: Session = Depends(get_db),
    user: models.Foydalanuvchi = Depends(auth.joriy_foydalanuvchi),
):
    playlist = db.query(models.Playlist).filter(models.Playlist.id == playlist_id, models.Playlist.egasi_id == user.id).first()
    if not playlist:
        raise HTTPException(status_code=404, detail="Playlist topilmadi")

    jami = sum(q.davomiylik_sekund for q in playlist.qoshiqlar)
    return {
        "playlist_nomi": playlist.nomi,
        "jami_sekund": jami,
        "jami_minut": round(jami / 60, 2),
        "qoshiqlar_soni": len(playlist.qoshiqlar),
    }
