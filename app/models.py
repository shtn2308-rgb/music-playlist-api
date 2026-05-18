from sqlalchemy import Column, ForeignKey, Integer, String, Table
from sqlalchemy.orm import relationship
from .database import Base

playlist_qoshiq = Table(
    "playlist_qoshiq",
    Base.metadata,
    Column("playlist_id", ForeignKey("playlistlar.id"), primary_key=True),
    Column("qoshiq_id", ForeignKey("qoshiqlar.id"), primary_key=True),
)


class Foydalanuvchi(Base):
    __tablename__ = "foydalanuvchilar"

    id = Column(Integer, primary_key=True, index=True)
    username = Column(String, unique=True, index=True, nullable=False)
    email = Column(String, unique=True, index=True, nullable=False)
    hashed_password = Column(String, nullable=False)

    qoshiqlar = relationship("Qoshiq", back_populates="egasi", cascade="all, delete-orphan")
    playlistlar = relationship("Playlist", back_populates="egasi", cascade="all, delete-orphan")


class Qoshiq(Base):
    __tablename__ = "qoshiqlar"

    id = Column(Integer, primary_key=True, index=True)
    nomi = Column(String, index=True, nullable=False)
    xonanda = Column(String, index=True, nullable=False)
    davomiylik_sekund = Column(Integer, nullable=False)
    egasi_id = Column(Integer, ForeignKey("foydalanuvchilar.id"), nullable=False)

    egasi = relationship("Foydalanuvchi", back_populates="qoshiqlar")
    playlistlar = relationship("Playlist", secondary=playlist_qoshiq, back_populates="qoshiqlar")


class Playlist(Base):
    __tablename__ = "playlistlar"

    id = Column(Integer, primary_key=True, index=True)
    nomi = Column(String, index=True, nullable=False)
    egasi_id = Column(Integer, ForeignKey("foydalanuvchilar.id"), nullable=False)

    egasi = relationship("Foydalanuvchi", back_populates="playlistlar")
    qoshiqlar = relationship("Qoshiq", secondary=playlist_qoshiq, back_populates="playlistlar")
