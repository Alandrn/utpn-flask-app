from encription import conectar_bd

conexion = conectar_bd()

if conexion:
    cursor = conexion.cursor()
    cursor.execute("SHOW TABLES")

    print("Tablas en la base de datos:")
    for tabla in cursor:
        print(tabla)

    conexion.close()
    print("🔒 Conexión cerrada")