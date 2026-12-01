from flask import Flask, render_template, request

app = Flask(__name__)

@app.route('/')
def inicio():
  return render_template('index.html')

@app.route('/ejercicio1', methods=['GET', 'POST'])
def ejercicio1():
  resultado = None
  error = None
  if request.method == 'POST':
    nombre = request.form['nombre']
    edad = int(request.form['edad'])
    cantidad = int(request.form['cantidad'])

    # Validación para evitar números negativos
    if edad < 0 or cantidad < 0:
      error = 'Error: No se permiten valores negativos.'
    else:
      precio_tarro = 9000
      total_sin_desc = cantidad * precio_tarro

      if 18 <= edad <= 30:
        descuento = total_sin_desc * 0.15
      elif edad > 30:
        descuento = total_sin_desc * 0.25
      else:
        descuento = 0.0

      total_a_pagar = total_sin_desc - descuento

      resultado = {
          'nombre': nombre,
          'total_sin_desc': total_sin_desc,
          'descuento': descuento,
          'total_a_pagar': total_a_pagar,
      }

  return render_template('ejercicio1.html', resultado=resultado, error=error)
@app.route('/ejercicio2', methods=['GET', 'POST'])
def ejercicio2():
  mensaje = None
  if request.method == 'POST':
    usuario = request.form['usuario']
    contrasena = request.form['contrasena']

    usuarios_db = {'juan': 'admin', 'pepe': 'user'}

    if usuario in usuarios_db and usuarios_db[usuario] == contrasena:
      if usuario == 'juan':
        mensaje = 'Bienvenido Administrador juan'
      elif usuario == 'pepe':
        mensaje = 'Bienvenido Usuario pepe'
    else:
      mensaje = 'Usuario o contraseña incorrectos'

  return render_template('ejercicio2.html', mensaje=mensaje)

if __name__ == '__main__':
  app.run(debug=True)