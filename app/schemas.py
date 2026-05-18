from pydantic import BaseModel, EmailStr, Field


class FoydalanuvchiYaratish(BaseModel):
    username: str = Field(..., example="nurbek")
    email: EmailStr = Field(..., example="nurbek@gmail.com")
    password: str = Field(..., min_length=6, example="123456")


class FoydalanuvchiJavob(BaseModel):
    id: int
    username: str
    email: EmailStr

    model_config = {"from_attributes": True}


class TokenJavob(BaseModel):
    access_token: str
    token_type: str = "bearer"


class QoshiqYaratish(BaseModel):
    nomi: str = Field(..., example="Yor Yor")
    xonanda: str = Field(..., example="Ozodbek Nazarbekov")
    davomiylik_sekund: int = Field(..., gt=0, example=240)


class QoshiqYangilash(BaseModel):
    nomi: str | None = Field(None, example="Yangi qo‘shiq nomi")
    xonanda: str | None = Field(None, example="Yangi xonanda")
    davomiylik_sekund: int | None = Field(None, gt=0, example=300)


class QoshiqJavob(BaseModel):
    id: int
    nomi: str
    xonanda: str
    davomiylik_sekund: int
    egasi_id: int

    model_config = {"from_attributes": True}


class PlaylistYaratish(BaseModel):
    nomi: str = Field(..., example="Mening sevimli qo‘shiqlarim")


class PlaylistJavob(BaseModel):
    id: int
    nomi: str
    egasi_id: int
    qoshiqlar: list[QoshiqJavob] = []

    model_config = {"from_attributes": True}


class DavomiylikJavob(BaseModel):
    playlist_nomi: str
    jami_sekund: int
    jami_minut: float
    qoshiqlar_soni: int
