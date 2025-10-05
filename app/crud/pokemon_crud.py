from sqlalchemy.orm import Session
from app.models.pokemon import Pokemon
from app.schemas.pokemon import PokemonCreate, PokemonUpdate

def create_pokemon(db: Session, pokemon: PokemonCreate):
    db_pokemon = Pokemon(**pokemon.dict())
    db.add(db_pokemon)
    db.commit()
    db.refresh(db_pokemon)
    return db_pokemon

def get_pokemons(db: Session):
    return db.query(Pokemon).all()

def get_pokemon(db: Session, pokemon_id: int):
    return db.query(Pokemon).filter(Pokemon.id == pokemon_id).first()

def update_pokemon(db: Session, pokemon_id: int, update_data: PokemonUpdate):
    db_pokemon = get_pokemon(db, pokemon_id)
    if db_pokemon:
        for key, value in update_data.dict(exclude_unset=True).items():
            setattr(db_pokemon, key, value)
        db.commit()
        db.refresh(db_pokemon)
    return db_pokemon

def delete_pokemon(db: Session, pokemon_id: int):
    db_pokemon = get_pokemon(db, pokemon_id)
    if db_pokemon:
        db.delete(db_pokemon)
        db.commit()
    return db_pokemon
