from repositories.cuenta_repository import CuentaRepository

class CuentaService:
    def __init__(self, repositorio: CuentaRepository):
        self.repo = repositorio

    def listar(self, usuario_id: int):
        """devuelve todas las cuentas del usuario"""
        return self.repo.listar_por_usuario(usuario_id)

    def obtener(self, cuenta_id: int, usuario_id: int):
        """busca una cuenta y devuelve None si no existe o no es del usuario"""
        return self.repo.obtener_por_id_y_usuario(cuenta_id, usuario_id)

    def crear(self, datos, usuario_id: int):
        """crea cuenta usando los datos del modelo Pydantic"""
        return self.repo.crear(datos.nombre, usuario_id)

    def borrar(self, cuenta_id: int, usuario_id: int):
        """borrar una cuenta, devuelve True si lo borro y False si no existía"""
        cuenta = self.repo.obtener_por_id_y_usuario(cuenta_id, usuario_id)
        if not cuenta:
            return False

        self.repo.borrar(cuenta)

        return True