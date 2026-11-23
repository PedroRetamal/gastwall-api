from fastapi import APIRouter, HTTPException, Depends
from sqlalchemy.orm import Session
from models.cuenta import CuentaInput, CuentaOutput
from database_sqlalchemy import SessionLocal, get_db
from repositories.cuenta_repository import CuentaRepository
from services.cuenta_service import CuentaService
from auth import verificar_token 

router = APIRouter()

#borrar una cuenta
@router.delete("/{cuenta_id}", status_code=204)
def borrar_cuenta(
    cuenta_id: int, 
    usuario: dict = Depends(verificar_token),
    db: Session = Depends(get_db)
):
    repo = CuentaRepository(db)
    service = CuentaService(repo)

    exito = service.borrar(cuenta_id, usuario["user_id"])

    if not exito:
        raise HTTPException(status_code=404, detail="Cuenta no encontrada")

    #204 no lleva cuerpo asi que no debe haber return

#lista las cuentas de un usuario
@router.get("")
def listar_cuentas(
    usuario: dict = Depends(verificar_token),
    db: Session = Depends(get_db)
):
    repo = CuentaRepository(db)
    service = CuentaService(repo)

    cuentas = service.listar(usuario["user_id"])

    return cuentas

# crear cuenta para un usuario
@router.post("", response_model=CuentaOutput, status_code=201)
#funcion para crear cuenta
def crear_cuenta(
    datos: CuentaInput, 
    usuario: dict = Depends(verificar_token),
    db: Session = Depends(get_db)
):
    repo = CuentaRepository(db)
    service = CuentaService(repo)

    nuevo = service.crear(datos, usuario["user_id"])

    return nuevo

