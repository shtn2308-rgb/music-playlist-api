"""
Local PostgreSQL database yaratish scripti.
Docker ishlatilmaydi.

Ishlatish:
    python scripts/setup_local_postgres.py

Bu script quyidagilarni yaratadi:
    database: music_playlist_db
    user: music_user
    password: music_password
"""
import getpass
import sys

import psycopg2
from psycopg2.extensions import ISOLATION_LEVEL_AUTOCOMMIT

DB_NAME = "music_playlist_db"
DB_USER = "music_user"
DB_PASSWORD = "music_password"
DB_HOST = "localhost"
DB_PORT = 5432


def connect_admin():
    candidates = [
        {"dbname": "postgres", "user": getpass.getuser(), "host": DB_HOST, "port": DB_PORT},
        {"dbname": "postgres", "user": "postgres", "host": DB_HOST, "port": DB_PORT},
    ]
    last_error = None
    for params in candidates:
        try:
            conn = psycopg2.connect(**params)
            conn.set_isolation_level(ISOLATION_LEVEL_AUTOCOMMIT)
            print(f"✅ PostgreSQL admin ulanish OK: user={params['user']}")
            return conn
        except Exception as exc:
            last_error = exc
    print("❌ PostgreSQLga ulanib bo‘lmadi.")
    print("Mac’da avval PostgreSQL ishga tushganini tekshiring:")
    print("  brew services start postgresql@16")
    print("yoki:")
    print("  brew services start postgresql")
    print("\nAsl xato:", last_error)
    sys.exit(1)


def exists(cursor, query, value):
    cursor.execute(query, (value,))
    return cursor.fetchone() is not None


def main():
    conn = connect_admin()
    cur = conn.cursor()

    if not exists(cur, "SELECT 1 FROM pg_roles WHERE rolname=%s", DB_USER):
        cur.execute(f"CREATE USER {DB_USER} WITH PASSWORD %s", (DB_PASSWORD,))
        print(f"✅ User yaratildi: {DB_USER}")
    else:
        cur.execute(f"ALTER USER {DB_USER} WITH PASSWORD %s", (DB_PASSWORD,))
        print(f"✅ User bor, password yangilandi: {DB_USER}")

    if not exists(cur, "SELECT 1 FROM pg_database WHERE datname=%s", DB_NAME):
        cur.execute(f"CREATE DATABASE {DB_NAME} OWNER {DB_USER}")
        print(f"✅ Database yaratildi: {DB_NAME}")
    else:
        print(f"✅ Database allaqachon bor: {DB_NAME}")

    cur.execute(f"GRANT ALL PRIVILEGES ON DATABASE {DB_NAME} TO {DB_USER}")
    cur.close()
    conn.close()

    print("\n🎉 PostgreSQL tayyor!")
    print(".env ichida shu DATABASE_URL bo‘lishi kerak:")
    print(f"DATABASE_URL=postgresql://{DB_USER}:{DB_PASSWORD}@{DB_HOST}:{DB_PORT}/{DB_NAME}")


if __name__ == "__main__":
    main()
