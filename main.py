from flask import Flask, render_template, request

app = Flask(__name__)

@app.route('/')
def index():
    return render_template('index.html')

@app.route('/ejercicio1',methods=['GET','POST'])
def ejercicio1():
    resultado=None

    if request.method == 'POST':
        nombre=request.form['nombre']
        edad=int(request.form['edad'])
        cantidad=int(request.form['cantidad'])

        precio_unitario = 9000
        total = cantidad * precio_unitario

        if edad < 18:
            descuento = 0
        elif edad <=30:
            descuento = 0.15
        else:
            descuento = 0.25

        total_a_pagar = total -(total * descuento)

        resultado = ( f'Comprador: {nombre} |'
                      f' Total sin descuento: {total} |'
                      f' Descuento: {descuento * 100:.0f}% |' 
                      f' Total a Pagar: ${total_a_pagar:.0f}')

    return render_template('ejercicio1.html',resultado=resultado)

@app.route('/ejercicio2', methods=['GET','POST'])
def ejercicio2():
    resultado=None
    if request.method == 'POST':
        usuario=request.form['usuario']
        password=request.form['password']

        if usuario == 'juan' and password == 'admin':
            resultado = 'Bienvenido administrador juan'

        elif usuario == 'pepe' and password == 'user':
            resultado = 'Bienvenido usuario pepe'
        else:
            resultado = 'Usuario o contraseña incorrectos'

    return render_template('ejercicio2.html',resultado=resultado)

if __name__ == '__main__':
    app.run(debug=True)
