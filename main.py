from flask import Flask, render_template, request

app = Flask(__name__)

@app.route('/')
def index():
    return render_template('index.html')

@app.route('/ejercicio1', methods=['GET','POST'])
def ejercicio1():
    nombre = ""
    edad = 0
    cantidad = 0
    total_sin = 0
    descuento = 0
    total_con = 0
    resultado = ""
    if request.method == 'POST':
        nombre = request.form['nombre']
        edad = int(request.form['edad'])
        cantidad = int(request.form['cantidad'])
        total_sin = cantidad * 9000
        if 18 <= edad <= 30:
            descuento = total_sin * 0.15
        elif edad > 30:
            descuento = total_sin * 0.25
        else:
            descuento = 0
        total_con = total_sin - descuento
        resultado = "calculado"
    return render_template('ejercicio1.html',
        nombre=nombre,
        edad=edad,
        cantidad=cantidad,
        total_sin=int(total_sin),
        descuento=int(descuento),
        total_con=int(total_con),
        resultado=resultado)

@app.route('/ejercicio2', methods=['GET','POST'])
def ejercicio2():
    nombre = ""
    contrasena = ""
    resultado = ""
    if request.method == 'POST':
        nombre = request.form['nombre']
        contrasena = request.form['contrasena']
        if nombre == "juan" and contrasena == "admin":
            resultado = "Bienvenido administrador juan"
        elif nombre == "pepe" and contrasena == "user":
            resultado = "Bienvenido usuario pepe"
        else:
            resultado = "Usuario o contraseña incorrectos"
    return render_template('ejercicio2.html', nombre=nombre, contrasena=contrasena, resultado=resultado)

if __name__ == '__main__':
    app.run(debug=True)
