# 1. Importamos la librería nativa de SQL para Python (SQLite)
import sqlite3

# 2. Creamos un canal de conexión hacia un archivo que se llamará 'empresa.db'
# Si el archivo no existe en tu carpeta, Python lo creará automáticamente en este instante.
conexion = sqlite3.connect('empresa.db')

# 3. Creamos un 'cursor'. El cursor es como el "puntero" o el mensajero que 
# se encarga de ejecutar las órdenes de SQL dentro de la base de datos.
cursor = conexion.cursor()

print("¡Paso 1 completado! Archivo 'empresa.db' creado y conectado.")

# 1. Usamos el cursor para enviar una orden en lenguaje SQL tradicional.
# Creamos la tabla 'empleados' si no existe.
cursor.execute('''
CREATE TABLE IF NOT EXISTS empleados (
    id_empleado INTEGER PRIMARY KEY,  -- Un número único que identifica a cada empleado
    nombre TEXT NOT NULL,             -- El nombre del empleado (no puede estar vacío)
    departamento TEXT,                -- El área donde trabaja
    salario REAL                      -- Su sueldo base en números decimales
)
''')

# 2. Creamos la tabla 'ventas'. Esta tabla se conecta con la anterior mediante el 'id_empleado'.
cursor.execute('''
CREATE TABLE IF NOT EXISTS ventas (
    id_venta INTEGER PRIMARY KEY AUTOINCREMENT, -- Se numera sola: 1, 2, 3...
    id_empleado INTEGER,                        -- Quién hizo la venta (conecta con empleados)
    monto REAL,                                 -- Cuánto dinero se recaudó en la venta
    fecha TEXT,                                 -- Cuándo se hizo
    FOREIGN KEY (id_empleado) REFERENCES empleados (id_empleado) -- Regla de unión relacional
)
''')

# 3. Guardamos los cambios estructurales en el archivo de la base de datos
conexion.commit()

print("¡Paso 2 completado! Tablas 'empleados' y 'ventas' estructuradas en SQL.")