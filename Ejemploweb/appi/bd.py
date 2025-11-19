import json
import mysql.connector

conexion = mysql.connector.connect(
    host="localhost",
    user="root",
    password="",
    database="trm41"
)

cursor = conexion.cursor()
archivo_json = "persona3.json"

with open(archivo_json, "r") as json_file:
    data = json.load(json_file)


tabla = "trm41"
campos = ("Nombre", "Edad", "Grupo")

for registro in data:
    valores = [registro[campo] for campo in campos]
    cursor.execute(f"INSERT INTO {tabla} ({', '.join(campos)}) VALUES (%s, %s, %s)", valores)

conexion.commit()
conexion.close()
