# Temirov Nurbek — Music Playlist API

FastAPI yordamida yaratilgan Music Playlist API. Endpointlar va Swagger matnlari o‘zbekcha qilingan.

Bu versiya imtihon uchun kuchaytirilgan:

- PostgreSQL qo‘llab-quvvatlaydi
- Render deploy uchun tayyor
- GitHub Actions CI/CD bor
- `.env` production config bor
- Docker ishlatilmagan

## Imkoniyatlar

- Ro‘yxatdan o‘tish
- Login qilish
- JWT token orqali himoyalangan API
- Qo‘shiq qo‘shish
- Qo‘shiqlar ro‘yxati
- Qo‘shiqni tahrirlash
- Qo‘shiqni o‘chirish
- Playlist yaratish
- Playlistga qo‘shiq qo‘shish
- Umumiy davomiylik hisoblash

## Local ishga tushirish — MacBook

```bash
cd music_playlist_api_production
python3 -m venv venv
source venv/bin/activate
pip install -r requirements.txt
cp .env.example .env
uvicorn app.main:app --reload
```

Swagger docs:

```txt
http://127.0.0.1:8000/docs
```

Localda default SQLite ishlaydi. Renderda esa PostgreSQL ishlaydi.

## Render deploy

Render saytida:

1. New + bosing
2. PostgreSQL yarating
3. Keyin New + → Web Service bosing
4. GitHub repositoryni ulang
5. Build Command:

```bash
pip install -r requirements.txt
```

6. Start Command:

```bash
uvicorn app.main:app --host 0.0.0.0 --port $PORT
```

7. Environment Variables qo‘shing:

```txt
DATABASE_URL = Render PostgreSQL Internal Database URL
SECRET_KEY = istalgan uzun maxfiy kalit
DEBUG = False
ACCESS_TOKEN_EXPIRE_MINUTES = 60
```

Deploy tugagandan keyin:

```txt
https://your-service-name.onrender.com/docs
```

## GitHub Actions CI/CD

`.github/workflows/ci-cd.yml` fayli bor.

Kod GitHubga push qilinganda:

1. Python o‘rnatiladi
2. Kutubxonalar o‘rnatiladi
3. Testlar ishga tushadi
4. Agar Render GitHub repositoryga ulangan bo‘lsa, Render avtomatik deploy qiladi

## API endpointlar

### Auth

```txt
POST /auth/register
POST /auth/login
```

### Qo‘shiqlar

```txt
POST /qoshiqlar/
GET /qoshiqlar/
GET /qoshiqlar/{qoshiq_id}
PUT /qoshiqlar/{qoshiq_id}
DELETE /qoshiqlar/{qoshiq_id}
```

### Playlistlar

```txt
POST /playlistlar/
GET /playlistlar/
GET /playlistlar/{playlist_id}
POST /playlistlar/{playlist_id}/qoshiq-qoshish/{qoshiq_id}
GET /playlistlar/{playlist_id}/davomiylik
```

## Imtihonda tushuntirish

Mening loyiham Music Playlist API deb nomlanadi. Bu loyiha FastAPI yordamida qilingan backend API hisoblanadi. Foydalanuvchi ro‘yxatdan o‘tadi, login qiladi va JWT token oladi. Token orqali qo‘shiq qo‘shish, qo‘shiqlarni ko‘rish, tahrirlash va o‘chirish mumkin.

Bundan tashqari foydalanuvchi playlist yaratadi va playlist ichiga qo‘shiqlarni qo‘shadi. Playlist ichidagi barcha qo‘shiqlarning davomiylik_sekund qiymati yig‘iladi va umumiy davomiylik hisoblanadi.

Database bilan ishlash uchun SQLAlchemy ORM ishlatilgan. Localda SQLite, productionda PostgreSQL ishlaydi. Maxfiy sozlamalar `.env` orqali boshqariladi. Loyiha Render serverga deploy qilinadi. CI/CD uchun GitHub Actions bor: kod GitHubga push qilinganda pipeline testlarni avtomatik ishga tushiradi, Render esa avtomatik deploy qiladi.

---

## Local PostgreSQL ishlatish

Bu versiyada PostgreSQL tayyor qilib qo‘shilgan. Docker ishlatilmaydi.

```bash
python3 -m venv venv
source venv/bin/activate
pip install -r requirements.txt
python scripts/setup_local_postgres.py
uvicorn app.main:app --reload
```

`.env` ichidagi database URL:

```env
DATABASE_URL=postgresql://music_user:music_password@localhost:5432/music_playlist_db
```

Batafsil: `POSTGRESQL_MAC_SETUP.md`
