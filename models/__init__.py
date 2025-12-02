# models/__init__.py

from database import db

# Importación de todos los modelos
from .usuario_model import Usuario
from .rol_model import Rol
from .cliente_model import Cliente
from .categoria_model import Categoria
from .producto_model import Producto
from .pedido_model import Pedido
from .detalle_pedido_model import DetallePedido
from .estado_model import EstadoPedido
from .metodo_pago_model import MetodoPago
from .inventario_model import InventarioMovimiento
