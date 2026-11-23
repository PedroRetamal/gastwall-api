from sqlalchemy.orm import Session
from models_sqlalchemy import Transaccion, Categoria, Cuenta

class TransaccionRepository:
    def __init__(self, db: Session):
        self.db = db

    def listar_por_usuario(self, usuario_id: int):
        """devuelve una lista con las transacciones del usuario"""
        return self.db.query(Transaccion).filter(Transaccion.usuario_id == usuario_id).all()


    def crear(self, monto: float, descripcion: str, categoria_id: int, cuenta_id: int, usuario_id: int):        
        """crea una transaccion y la guarda en la base de datos"""
        nuevo = Transaccion(
                monto= monto,
                descripcion= descripcion,
                categoria_id= categoria_id,
                cuenta_id= cuenta_id,
                usuario_id=usuario_id
        )
        self.db.add(nuevo)
        self.db.commit()
        self.db.refresh(nuevo)
        return nuevo