from fastapi import APIRouter, HTTPException, Depends
from sqlalchemy.orm import Session
from models.transaccion import TransaccionInput, TransaccionOutput
from database_sqlalchemy import SessionLocal, get_db
from repositories.transaccion_repository import TransaccionRepository
from repositories.cuenta_repository import CuentaRepository
from repositories.categoria_repository import CategoriaRepository
from services.transaccion_service import TransaccionService
from auth import verificar_token 
from exceptions import CategoriaNoEncontradaError,CuentaNoEncontradaError

router = APIRouter()

#lista las transacciones de un usuario
@router.get("")
def listar_transacciones(
    usuario: dict = Depends(verificar_token),
    db: Session = Depends(get_db)
):
    repo_transaccion = TransaccionRepository(db)
    repo_categoria = CategoriaRepository(db)
    repo_cuenta = CuentaRepository(db)
    service = TransaccionService(repo_transaccion, repo_categoria, repo_cuenta)

    transacciones = service.listar(usuario["user_id"])

    return transacciones

# crear transaccion para un usuario
@router.post("", response_model=TransaccionOutput, status_code=201)
#funcion para crear transaccion
def crear_transaccion(
    datos: TransaccionInput, 
    usuario: dict = Depends(verificar_token),
    db: Session = Depends(get_db)
):
    repo_transaccion = TransaccionRepository(db)
    repo_categoria = CategoriaRepository(db)
    repo_cuenta = CuentaRepository(db)
    service = TransaccionService(repo_transaccion, repo_categoria, repo_cuenta)
    try:
        nuevo = service.crear(datos, usuario["user_id"]) 
    except CategoriaNoEncontradaError as error:
        raise HTTPException(status_code=400, detail=str(error))
    except CuentaNoEncontradaError as error:
            raise HTTPException(status_code=400, detail=str(error))
    return nuevo


