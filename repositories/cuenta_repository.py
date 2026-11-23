from sqlalchemy.orm import Session
from models_sqlalchemy import Cuenta

class CuentaRepository:
    def __init__(self, db: Session):
        self.db = db

    def listar_por_usuario(self, usuario_id: int):
        """devuelve una lista con las cuentas del usuario"""
        return self.db.query(Cuenta).filter(Cuenta.usuario_id == usuario_id).all()

    def obtener_por_id_y_usuario(self, cuenta_id: int, usuario_id: int):
        """busca una Cuenta por su id, pero solo si pertenece al usuario"""
        cuenta = self.db.query(Cuenta).filter(Cuenta.id == cuenta_id, Cuenta.usuario_id == usuario_id).first()

        if not cuenta:
            return None

        return cuenta

    def crear(self, nombre: str, usuario_id: int):
        """crea una cuenta y la guarda en la base de datos"""
        nuevo = Cuenta(
                nombre= nombre,
                usuario_id=usuario_id
        )
        self.db.add(nuevo)
        self.db.commit()
        self.db.refresh(nuevo)
        return nuevo


    def borrar(self, cuenta):
        """borra una cuenta de la base de datos"""
        self.db.delete(cuenta)
        self.db.commit()