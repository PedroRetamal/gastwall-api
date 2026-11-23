from repositories.transaccion_repository import TransaccionRepository
from repositories.categoria_repository import CategoriaRepository
from repositories.cuenta_repository import CuentaRepository
from exceptions import CategoriaNoEncontradaError, CuentaNoEncontradaError

class TransaccionService:
    def __init__(self, repo_transaccion: TransaccionRepository, repo_categoria: CategoriaRepository, repo_cuenta: CuentaRepository):
        self.repo_transaccion = repo_transaccion
        self.repo_categoria = repo_categoria
        self.repo_cuenta = repo_cuenta

    def listar(self, usuario_id: int):
        return self.repo_transaccion.listar_por_usuario(usuario_id)

    def crear(self, datos, usuario_id: int):
        #Validar que la categoría existe y pertenece al usuario
        categoria = self.repo_categoria.obtener_por_id_y_usuario(datos.categoria_id, usuario_id)
        if not categoria:
            raise CategoriaNoEncontradaError("La categoría no existe o no te pertenece")

        #Validar que la cuenta existe y pertenece al usuario
        cuenta = self.repo_cuenta.obtener_por_id_y_usuario(datos.cuenta_id, usuario_id)
        if not cuenta:
            raise CuentaNoEncontradaError("La cuenta no existe o no te pertenece")

        #Si todo está bien, crear la transacción
        return self.repo_transaccion.crear(
            monto=datos.monto,
            descripcion=datos.descripcion,
            categoria_id=datos.categoria_id,
            cuenta_id=datos.cuenta_id,
            usuario_id=usuario_id
        )