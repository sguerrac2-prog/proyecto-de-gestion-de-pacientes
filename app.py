from flask import Flask, render_template, request, redirect
from flask_mysqldb import MySQL

app = Flask(__name__)

# Configuración de MySQL
app.config['MYSQL_HOST'] = 'localhost'
app.config['MYSQL_USER'] = 'root'
app.config['MYSQL_PASSWORD'] = 'admin'  # O la contraseña real de tu base
app.config['MYSQL_DB'] = 'gestion_pacientes'

mysql = MySQL(app)

# Ruta principal
@app.route('/')
def index():
    return render_template('registro.html')

# Guardar paciente
@app.route('/guardar', methods=['POST'])
def guardar():
    nombre = request.form['nombre']
    apellido = request.form['apellido']
    fecha_nacimiento = request.form['fecha_nacimiento']
    genero = request.form['genero']
    direccion = request.form['direccion']
    telefono = request.form['telefono']
    email = request.form['email']

    cur = mysql.connection.cursor()
    cur.execute("""
        INSERT INTO pacientes (nombre, apellido, fecha_nacimiento, genero, direccion, telefono, email)
        VALUES (%s, %s, %s, %s, %s, %s, %s)
    """, (nombre, apellido, fecha_nacimiento, genero, direccion, telefono, email))
    mysql.connection.commit()
    cur.close()

    return redirect('/')

# Ver pacientes
@app.route('/pacientes')
def pacientes():
    cur = mysql.connection.cursor()
    cur.execute("SELECT * FROM pacientes")
    pacientes = cur.fetchall()
    cur.close()
    return render_template('lista_pacientes.html', pacientes=pacientes)

@app.route('/editar/<int:id>')
def editar(id):
    cur = mysql.connection.cursor()
    cur.execute("SELECT * FROM pacientes WHERE id = %s", (id,))
    paciente = cur.fetchone()
    cur.close()
    return render_template('editar_paciente.html', paciente=paciente)

@app.route('/actualizar/<int:id>', methods=['POST'])
def actualizar(id):
    if request.method == 'POST':
        nombre = request.form['nombre']
        apellido = request.form['apellido']
        fecha_nacimiento = request.form['fecha_nacimiento']
        genero = request.form['genero']
        direccion = request.form['direccion']
        telefono = request.form['telefono']
        email = request.form['email']

        cur = mysql.connection.cursor()
        cur.execute("""
            UPDATE pacientes
            SET nombre=%s, apellido=%s, fecha_nacimiento=%s, genero=%s,
                direccion=%s, telefono=%s, email=%s
            WHERE id=%s
        """, (nombre, apellido, fecha_nacimiento, genero, direccion, telefono, email, id))
        mysql.connection.commit()
        cur.close()

        return redirect('/pacientes')

@app.route('/eliminar/<int:id>')
def eliminar(id):
    cur = mysql.connection.cursor()
    cur.execute("DELETE FROM pacientes WHERE id = %s", (id,))
    mysql.connection.commit()
    cur.close()
    return redirect('/pacientes')

print(app.url_map)  # 👈 Esto imprime todas las rutas registradas

# Ejecutar app
if __name__ == '__main__':
    app.run(debug=True)

