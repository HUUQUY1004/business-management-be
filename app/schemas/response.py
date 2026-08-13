from pydantic import BaseModel


class PairToken(BaseModel):
    access_token: str
    refresh_token: str
    token_type: str = "bearer"
