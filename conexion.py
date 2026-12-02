import mysql.connector
from mysql.connector import Error


def obtener_conexion():
    try:
        conexion = mysql.connector.connect(
            host="localhost",
            user="root",
            password="",
            database="pokemon_db",
            charset="utf8mb4",
        )
        if conexion.is_connected():
            return conexion
    except Error as e:
        print(f"Error al conectar: {e}")
    return None


if __name__ == "__main__":
    conn = obtener_conexion()
    if conn and conn.is_connected():
        print("Conexión exitosa a MySQL en XAMPP.")
        conn.close()