from fastapi import FastAPI
from app.api import pokemon_routes
from app.db.database import Base, engine

Base.metadata.create_all(bind=engine)

app = FastAPI(title="PokéAPI Clone")

app.include_router(pokemon_routes.router, prefix="/pokemons", tags=["Pokémons"])
