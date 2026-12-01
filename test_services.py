import pytest
from services.usuario_service import UsuarioService
from exceptions import UsuarioYaExisteError
from services.categoria_service import CategoriaService
from services.cuenta_service import CuentaService
from services.transaccion_service import TransaccionService
from exceptions import CategoriaNoEncontradaError, CuentaNoEncontradaError
from models.categoria import CategoriaInput
from models.cuenta import CuentaInput
from models.transaccion import TransaccionInput

class FakeUsuarioRepository:
    def __init__(self):
        self.usuarios = {}
    def obtener_por_username(self, username):
        return self.usuarios.get(username)
    def crear(self, username, password_hash):
        class UsuarioFalso:
            def __init__(self, id, username, password_hash):
                self.id = id
                self.username = username
                self.password_hash = password_hash
        nuevo = UsuarioFalso(len(self.usuarios) + 1, username, password_hash)
        self.usuarios[username] = nuevo
        return nuevo

# --- Fakes para Categoría y Cuenta ---
class FakeCategoriaRepository:
    def __init__(self):
        self.categorias = {}
    def crear(self, nombre, tipo, usuario_id):
        class CategoriaFalsa:
            def __init__(self, id, nombre, tipo, usuario_id):
                self.id = id
                self.nombre = nombre
                self.tipo = tipo
                self.usuario_id = usuario_id
        nueva = CategoriaFalsa(len(self.categorias) + 1, nombre, tipo, usuario_id)
        self.categorias[nueva.id] = nueva
        return nueva
    def obtener_por_id_y_usuario(self, categoria_id, usuario_id):
        categoria = self.categorias.get(categoria_id)
        if categoria and categoria.usuario_id == usuario_id:
            return categoria
        return None

class FakeCuentaRepository:
    def __init__(self):
        self.cuentas = {}
    def crear(self, nombre, usuario_id):
        class CuentaFalsa:
            def __init__(self, id, nombre, usuario_id):
                self.id = id
                self.nombre = nombre
                self.usuario_id = usuario_id
        nueva = CuentaFalsa(len(self.cuentas) + 1, nombre, usuario_id)
        self.cuentas[nueva.id] = nueva
        return nueva
    def obtener_por_id_y_usuario(self, cuenta_id, usuario_id):
        cuenta = self.cuentas.get(cuenta_id)
        if cuenta and cuenta.usuario_id == usuario_id:
            return cuenta
        return None

class FakeTransaccionRepository:
    def __init__(self):
        self.transacciones = []
    def crear(self, monto, descripcion, categoria_id, cuenta_id, usuario_id):
        #calcular el ID con el self del repositorio que tiene self.transacciones
        nuevo_id = len(self.transacciones) + 1

        class TransaccionFalsa:
            def __init__(self, id, monto, descripcion, categoria_id, cuenta_id, usuario_id):
                self.id = id
                self.monto = monto
                self.descripcion = descripcion
                self.categoria_id = categoria_id
                self.cuenta_id = cuenta_id
                self.usuario_id = usuario_id
                
        nueva = TransaccionFalsa(nuevo_id ,monto, descripcion, categoria_id, cuenta_id, usuario_id)
        self.transacciones.append(nueva)
        return nueva

# --- Tests de Categoría ---
def test_crear_categoria_exitosa():
    repo = FakeCategoriaRepository()
    service = CategoriaService(repo)
    datos = CategoriaInput(nombre="Comida", tipo="gasto")
    categoria = service.crear(datos, usuario_id=1)
    assert categoria.nombre == "Comida"
    assert categoria.tipo == "gasto"
    assert categoria.usuario_id == 1

# --- Tests de Cuenta ---
def test_crear_cuenta_exitosa():
    repo = FakeCuentaRepository()
    service = CuentaService(repo)
    datos = CuentaInput(nombre="Banco Estado")
    cuenta = service.crear(datos, usuario_id=1)
    assert cuenta.nombre == "Banco Estado"
    assert cuenta.usuario_id == 1

# --- Tests de Transacción ---
def test_crear_transaccion_exitosa():
    # 1. Preparamos los repositorios falsos
    repo_transaccion = FakeTransaccionRepository()
    repo_categoria = FakeCategoriaRepository()
    repo_cuenta = FakeCuentaRepository()
    
    # 2. Creamos una categoría y una cuenta para el usuario 1
    cat_service = CategoriaService(repo_categoria)
    cat_service.crear(CategoriaInput(nombre="Sueldo", tipo="ingreso"), usuario_id=1)
    
    cta_service = CuentaService(repo_cuenta)
    cta_service.crear(CuentaInput(nombre="Efectivo"), usuario_id=1)
    
    # 3. Preparamos el servicio de transacciones
    trans_service = TransaccionService(repo_transaccion, repo_categoria, repo_cuenta)
    
    # 4. Creamos la transacción
    datos = TransaccionInput(monto=1000.0, descripcion="Pago de sueldo", categoria_id=1, cuenta_id=1)
    transaccion = trans_service.crear(datos, usuario_id=1)
    
    assert transaccion.monto == 1000.0
    assert transaccion.descripcion == "Pago de sueldo"
    assert transaccion.usuario_id == 1

def test_crear_transaccion_con_categoria_invalida():
    repo_transaccion = FakeTransaccionRepository()
    repo_categoria = FakeCategoriaRepository()
    repo_cuenta = FakeCuentaRepository()
    
    # Creamos una cuenta pero NO una categoría
    cta_service = CuentaService(repo_cuenta)
    cta_service.crear(CuentaInput(nombre="Efectivo"), usuario_id=1)
    
    trans_service = TransaccionService(repo_transaccion, repo_categoria, repo_cuenta)
    
    datos = TransaccionInput(monto=1000.0, descripcion="Pago", categoria_id=99, cuenta_id=1)
    
    # Debe lanzar CategoriaNoEncontradaError porque la categoría 99 no existe
    with pytest.raises(CategoriaNoEncontradaError):
        trans_service.crear(datos, usuario_id=1)

def test_registrar_usuario_exitoso():
    repo = FakeUsuarioRepository()
    # El AuthService puede ser None, no se usa en registrar
    service = UsuarioService(repo, None) 
    resultado = service.registrar("pedro", "password123")
    assert resultado.username == "pedro"
    assert resultado.password_hash.startswith("$2b$")

def test_registrar_usuario_duplicado():
    repo = FakeUsuarioRepository()
    service = UsuarioService(repo, None)
    service.registrar("pedro", "password123")
    with pytest.raises(UsuarioYaExisteError):
        service.registrar("pedro", "otra_password")

