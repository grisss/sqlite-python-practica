import sqlite3

conexion = sqlite3.connect("empresa.db")
cursor = conexion.cursor()

cursor.execute("""
CREATE TABLE IF NOT EXISTS empleados (
    id INTEGER PRIMARY KEY,
    nombre TEXT,
    salario REAL
)
""")

conexion.commit()
conexion.close()

print("Base de datos y tabla creadas correctamente.")

cursor.execute("INSERT INTO empleados (nombre, salario) VALUES ('Ana', 2500)")