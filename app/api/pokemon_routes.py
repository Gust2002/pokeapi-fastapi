from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from app.db.database import SessionLocal
from app.schemas.pokemon import PokemonCreate, PokemonUpdate, Pokemon
from app.crud import pokemon_crud

router = APIRouter()

# Dependency para obter a sessão do banco
def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()

@router.post("/", response_model=Pokemon, status_code=201)
def create_pokemon(pokemon: PokemonCreate, db: Session = Depends(get_db)):
    return pokemon_crud.create_pokemon(db, pokemon)

@router.get("/", response_model=list[Pokemon])
def list_pokemons(db: Session = Depends(get_db)):
    return pokemon_crud.get_pokemons(db)

@router.get("/{pokemon_id}", response_model=Pokemon)
def get_pokemon(pokemon_id: int, db: Session = Depends(get_db)):
    pokemon = pokemon_crud.get_pokemon(db, pokemon_id)
    if not pokemon:
        raise HTTPException(status_code=404, detail="Pokémon não encontrado")
    return pokemon

@router.put("/{pokemon_id}", response_model=Pokemon)
def update_pokemon(pokemon_id: int, update_data: PokemonUpdate, db: Session = Depends(get_db)):
    pokemon = pokemon_crud.update_pokemon(db, pokemon_id, update_data)
    if not pokemon:
        raise HTTPException(status_code=404, detail="Pokémon não encontrado")
    return pokemon

@router.delete("/{pokemon_id}", status_code=204)
def delete_pokemon(pokemon_id: int, db: Session = Depends(get_db)):
    pokemon = pokemon_crud.delete_pokemon(db, pokemon_id)
    if not pokemon:
        raise HTTPException(status_code=404, detail="Pokémon não encontrado")
