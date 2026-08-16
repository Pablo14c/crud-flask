from flask import Flask, render_template, request, redirect

app = Flask(__name__)

tareas = ["Estudiar Flask", "Aprobar el taller"]

@app.route('/')
def inicio():
    return render_template('index.html', lista=tareas)

@app.route('/agregar', methods=['POST'])
def agregar():
    nueva_tarea = request.form.get('tarea')
    if nueva_tarea:
        tareas.append(nueva_tarea)
    return redirect('/')

@app.route('/eliminar/<int:posicion>')
def eliminar(posicion):
    if 0 <= posicion < len(tareas):
        tareas.pop(posicion)
    return redirect('/')

if __name__ == '__main__':
    app.run(debug=True)