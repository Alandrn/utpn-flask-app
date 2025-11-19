from flask import Flask, render_template_string, request
import os
from encription import conectar_bd

app = Flask(__name__)

# Página principal con login y lista de tablas
html_login = """
<!doctype html>
<html>
<head>
    <title>Login BD UTPN</title>
    <style>
        body { font-family: Arial, sans-serif; padding: 20px; background-color: #f4f6f8; }
        h2 { color: #333; }
        input[type="password"] { padding: 8px; width: 200px; }
        input[type="submit"] { padding: 8px 16px; margin-left: 10px; background-color: #0078d7; color: white; border: none; border-radius: 4px; }
        .error { color: red; font-weight: bold; }
        .success { color: green; font-weight: bold; }
        ul { margin-top: 10px; list-style-type: none; padding: 0; }
        li a { text-decoration: none; color: #0078d7; }
        li a:hover { text-decoration: underline; }
    </style>
</head>
<body>
    <h2>🔐 Ingrese contraseña de la BD</h2>
    <form method="post">
        <input type="password" name="password" placeholder="Contraseña" value="">
        <input type="submit" value="Conectar">
    </form>

    {% if mensaje %}
        <p class="{{ 'success' if '✅' in mensaje else 'error' }}">{{ mensaje }}</p>
    {% endif %}

    {% if tablas %}
        <h3>📋 Tablas en la base de datos:</h3>
        <ul>
        {% for tabla in tablas %}
            <li><a href="/tabla/{{ tabla }}">{{ tabla }}</a></li>
        {% endfor %}
        </ul>
    {% endif %}
</body>
</html>
"""

# Vista para mostrar registros de una tabla
html_tabla = """
<!doctype html>
<html>
<head>
    <title>Contenido de {{ nombre }}</title>
    <style>
        body { font-family: Arial; padding: 20px; background-color: #f4f6f8; }
        table { border-collapse: collapse; width: 100%; background-color: white; }
        th, td { border: 1px solid #ccc; padding: 8px; text-align: left; }
        th { background-color: #0078d7; color: white; }
        tr:nth-child(even) { background-color: #f9f9f9; }
        a { margin-top: 20px; display: inline-block; color: #0078d7; text-decoration: none; }
    </style>
</head>
<body>
    <h2>📄 Registros en la tabla: {{ nombre }}</h2>
    {% if registros %}
    <table>
        <tr>
        {% for col in columnas %}
            <th>{{ col }}</th>
        {% endfor %}
        </tr>
        {% for fila in registros %}
        <tr>
            {% for celda in fila %}
            <td>{{ celda }}</td>
            {% endfor %}
        </tr>
        {% endfor %}
    </table>
    {% else %}
        <p>No hay registros en esta tabla.</p>
    {% endif %}
    <a href="/">🔙 Volver al inicio</a>
</body>
</html>
"""

@app.route("/", methods=["GET", "POST"])
def login():
    mensaje = ""
    tablas = []
    if request.method == "POST":
        os.environ["DB_PASS"] = request.form.get("password", "")
        conexion = conectar_bd()
        if conexion:
            try:
                cursor = conexion.cursor()
                cursor.execute("SHOW TABLES")
                tablas = [t[0] for t in cursor.fetchall()]
                mensaje = "✅ Conexión exitosa a la base de datos"
            except Exception as e:
                mensaje = f"❌ Error al consultar tablas: {e}"
            finally:
                conexion.close()
        else:
            mensaje = "❌ Error en la conexión, revisa la contraseña"
    return render_template_string(html_login, mensaje=mensaje, tablas=tablas)

@app.route("/tabla/<nombre>")
def ver_tabla(nombre):
    registros = []
    columnas = []
    conexion = conectar_bd()
    if conexion:
        try:
            cursor = conexion.cursor()
            cursor.execute(f"SELECT * FROM {nombre}")
            registros = cursor.fetchall()
            columnas = [desc[0] for desc in cursor.description]
        except Exception as e:
            return f"<p>Error al consultar la tabla: {e}</p>"
        finally:
            conexion.close()
    else:
        return "<p>Error al conectar con la base de datos</p>"
    return render_template_string(html_tabla, nombre=nombre, columnas=columnas, registros=registros)

if __name__ == "__main__":
    app.run(debug=True)