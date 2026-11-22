from repositories.categoria_repository import CategoriaRepository

class CategoriaService:
    def __init__(self, repositorio: CategoriaRepository):
        self.repo = repositorio

    def listar(self, usuario_id: int):
        """devuelve todas las categorias del usuario"""
        return self.repo.listar_por_usuario(usuario_id)

    def obtener(self, categoria_id: int, usuario_id: int):
        """busca una categoria y devuelve None si no existe o no es del usuario"""
        return self.repo.obtener_por_id_y_usuario(categoria_id, usuario_id)

    def crear(self, datos, usuario_id: int):
        """crea categoria usando los datos del modelo Pydantic"""
        return self.repo.crear(datos.nombre, datos.tipo, usuario_id)

    def borrar(self, categoria_id: int, usuario_id: int):
        """borrar una categoria, devuelve True si lo borro y False si no existía"""
        categoria = self.repo.obtener_por_id_y_usuario(categoria_id, usuario_id)
        if not categoria:
            return False

        self.repo.borrar(categoria)

        return True