import pandas as pd
from sqlalchemy import create_engine

def init():
    # Inicializar los datos de conexión
    user = "root"  # Usuario de MySQL
    password = ""  # Contraseña de MySQL (si es necesario, ponla aquí)
    host = "localhost"  # Dirección del servidor
    port = "3306"  # Puerto de MySQL
    database = "tareas"  # Base de datos a la que te conectarás

    # Crear la cadena de conexión
    connection_str = f'mysql+mysqlconnector://{user}:{password}@{host}:{port}/{database}'
    
    # Establecer la conexión a la base de datos
    engine = create_engine(connection_str)

    return engine

def fetch_and_save_data():
    # Inicializar la conexión
    engine = init()

    # Consulta a la tabla 'productos'
    df = pd.read_sql("SELECT * FROM productos", engine)

    # Guardar los datos en un archivo CSV
    df.to_csv("reporte_productos.csv", index=False, encoding='utf-8-sig')

    print("✅ Archivo CSV generado como 'reporte_productos.csv'")

# Llamar a la función para ejecutar el proceso
fetch_and_save_data()
pd.options.display.max_rows = 9999
df = pd.DataFrame("Pandas/reporte_productos.csv")

print(df) 