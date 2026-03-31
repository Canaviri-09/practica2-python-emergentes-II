from flask import Flask
app = Flask(__name__)

tareas = [
    {'id': 1, 'tarea':'Estudiar flask'},
    {'id': 2, 'tarea':'Desarrollar una API'},
    {'id': 3, 'tarea':'Crear una aplicacion'},
    {'id': 4, 'tarea':'Aprender Apis'},
]

@app.route('/')
def index():
    return '<h1>Hola desde Flask </h1>'

@app.route('/contacto')
def contacto():
    return '<h1>Contacto</h1>'

@app.route('/servicios')
def servicios():
    return '<h1>Servicios</h1>'

@app.route('/saludo')
def saludo(nombre):
    return '<h1>hola, {nombre}!</h1>'

@app.route('/producto/<categoria>/<producto>')
def producto(categoria,producto):
    return f'<h1>producto, {producto}!</h1><p>categoria: {categoria}</p>'

@app.route('/suma/<int:num1>/<int:num2>')
def suma(num1,num2):
    resultado=num1+num2
    return f'<h1>Suma: {resultado}</p>'


@app.route('/api/tareas')
def obtener_tareas():
    return jsonify(tareas)

if __name__ == '__main__':
    app.run()
