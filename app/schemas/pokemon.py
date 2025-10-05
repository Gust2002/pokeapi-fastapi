from pydantic import BaseModel

class PokemonBase(BaseModel):
    name: str
    type: str
    level: int

class PokemonCreate(PokemonBase):
    pass

class PokemonUpdate(BaseModel):
    type: str | None = None
    level: int | None = None

class Pokemon(PokemonBase):
    id: int

    class Config:
        orm_mode = True
