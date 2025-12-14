import mysql.connector
from mysql.connector import Error

def get_connection():
    try:
        # Intenta la conexión con tus credenciales
        conn = mysql.connector.connect(
            host="localhost",
            user="root",
            password="",
            database="crud_fastapi"
        )
        
        return conn
    
    except Error as e:
        # Imprime el error EXACTO en la terminal de Uvicorn
        print(f"--- ERROR DE CONEXIÓN A LA BASE DE DATOS ---")
        print(f"Mensaje de MySQL: {e}")
        print("VERIFICAR: 1) Servidor MySQL (XAMPP/WAMP) está ACTIVO. 2) Contraseña/DB name son correctos.")
        print("---------------------------------------------")
        
        # Levanta una excepción para que FastAPI devuelva el 500
        raise ConnectionError("Fallo en la conexión a la base de datos.")
