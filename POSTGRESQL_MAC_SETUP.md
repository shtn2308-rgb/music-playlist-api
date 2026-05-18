# Mac’da PostgreSQL bilan ishga tushirish

Docker kerak emas.

## 1. PostgreSQL o‘rnatish

Agar PostgreSQL o‘rnatilmagan bo‘lsa:

```bash
brew install postgresql@16
brew services start postgresql@16
```

Agar `postgresql@16` topilmasa:

```bash
brew install postgresql
brew services start postgresql
```

## 2. Kutubxonalarni o‘rnatish

```bash
python3 -m venv venv
source venv/bin/activate
pip install -r requirements.txt
```

## 3. PostgreSQL database yaratish

```bash
python scripts/setup_local_postgres.py
```

Bu script yaratadi:

```txt
database: music_playlist_db
user: music_user
password: music_password
```

## 4. .env tekshirish

`.env` ichida shu qator bo‘lishi kerak:

```env
DATABASE_URL=postgresql://music_user:music_password@localhost:5432/music_playlist_db
```

## 5. Serverni ishga tushirish

```bash
uvicorn app.main:app --reload
```

Swagger:

```txt
http://127.0.0.1:8000/docs
```

## 6. Xato chiqsa

Agar `could not translate host name "host"` chiqsa, `.env` ichida eski fake URL qolgan bo‘ladi. Uni yuqoridagi real local URL bilan almashtiring.

Agar `connection refused` chiqsa, PostgreSQL ishlamayapti:

```bash
brew services start postgresql@16
```
