from fastapi import FastAPI
from .database import Base, engine
from .routers import auth_router, qoshiqlar, playlistlar
from .config import settings

Base.metadata.create_all(bind=engine)

app = FastAPI(
    title=settings.APP_NAME,
    description=(
        "Qo‘shiqlar va dakjds playlistlarni boshqaradigan FastAPI backend API. "
        "Swagger endpointlari o‘zbekcha qilingan. PostgreSQL, AWS EC2 deploy, "
        "Nginx, systemd, .env va GitHub Actions CI/CD uchun tayyorlangan. "
        "AUTO DEPLOY TEST 🔥"
    ),
    version=settings.APP_VERSION,
)

app.include_router(auth_router.router)
app.include_router(qoshiqlar.router)
app.include_router(playlistlar.router)


@app.get("/", tags=["Asosiy sahifa"], summary="API ishlayotganini tekshirish")
def asosiy_sahifa():
    return {
        "xabar": "Music Playlist API production versiya ishlayapti",
        "docs": "/docs",
        "database": "PostgreSQL Renderda, SQLite localda",
    }
