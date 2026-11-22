from sqlalchemy.orm import Session
from models_sqlalchemy import Categoria

class CategoriaRepository:
    def __init__(self, db: Session):
        self.db = db

    def listar_por_usuario(self, usuario_id: int):
        """devuelve una lista con las categorias del usuario"""
        return self.db.query(Categoria).filter(Categoria.usuario_id == usuario_id).all()

    def obtener_por_id_y_usuario(self, categoria_id: int, usuario_id: int):
        """busca una categoria por su id, pero solo si pertenece al usuario"""
        categoria = self.db.query(Categoria).filter(Categoria.id == categoria_id, Categoria.usuario_id == usuario_id).first()

        if not categoria:
            return None

        return categoria

    def crear(self, nombre: str, tipo: str, usuario_id: int):
        """crea una categoria y la guarda en la base de datos"""
        nuevo = Categoria(
                nombre= nombre,
                tipo= tipo,
                usuario_id=usuario_id
        )
        self.db.add(nuevo)
        self.db.commit()
        self.db.refresh(nuevo)
        return nuevo


    def borrar(self, categoria):
        """borra una categoria de la base de datos"""
        self.db.delete(categoria)
        self.db.commit()