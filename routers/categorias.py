from fastapi import APIRouter, HTTPException, Depends
from sqlalchemy.orm import Session
from models.categoria import CategoriaInput, CategoriaOutput
from database_sqlalchemy import SessionLocal, get_db
from repositories.categoria_repository import CategoriaRepository
from services.categoria_service import CategoriaService
from auth import verificar_token 

router = APIRouter()

#borrar una categoria
@router.delete("/{categoria_id}", status_code=204)
def borrar_categoria(
    categoria_id: int, 
    usuario: dict = Depends(verificar_token),
    db: Session = Depends(get_db)
):
    repo = CategoriaRepository(db)
    service = CategoriaService(repo)

    exito = service.borrar(categoria_id, usuario["user_id"])

    if not exito:
        raise HTTPException(status_code=404, detail="Categoría no encontrada")

    #204 no lleva cuerpo asi que no debe haber return

#lista las categorias de un usuario
@router.get("")
def listar_categorias(
    usuario: dict = Depends(verificar_token),
    db: Session = Depends(get_db)
):
    repo = CategoriaRepository(db)
    service = CategoriaService(repo)

    categorias = service.listar(usuario["user_id"])

    return categorias

# crear categoria para un usuario
@router.post("", response_model=CategoriaOutput, status_code=201)
#funcion para crear categoria
def crear_categoria(
    datos: CategoriaInput, 
    usuario: dict = Depends(verificar_token),
    db: Session = Depends(get_db)
):
    repo = CategoriaRepository(db)
    service = CategoriaService(repo)

    nuevo = service.crear(datos, usuario["user_id"])

    return nuevo

