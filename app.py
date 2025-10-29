from flask import Flask, render_template, request, redirect, url_for
import os
import json

app = Flask(__name__)

def cargar_productos():
    
    if not os.path.exists("productos.json"):
        return []
    
    with open("productos.json", "r", encoding="utf-8") as archivo:
        try:
            return json.load(archivo)
        
        except json.JSONDecodeError:
            return []
        
def guardar_productos(lista):
    with open("productos.json", "w", encoding="utf-8") as archivo:
        json.dump(lista, archivo, ensure_ascii=False, indent=2)

@app.route('/')

def inicio():
    productos = cargar_productos()
    return render_template('index.html', productos=productos)

#🌟RUTA DE AGREGAR
@app.route('/agregar', methods=['GET', 'POST'])
def agregar():
    if request.method == 'POST':
        nombre = request.form.get('nombre')
        precio = request.form.get('precio')
        stock = request.form.get('stock')
        descripcion = request.form.get('descripcion')
        
        if not nombre:
            return "El nombre es obligatorio"
        
        productos = cargar_productos()
        
        nuevo = {
            "nombre":nombre,
            "precio": float(precio) if precio else 0,
            "stock": int(stock) if stock else 0,
            "descripcion": descripcion
        }
        
        productos.append(nuevo)
        guardar_productos(productos)
        
        return redirect(url_for('inicio'))
    
    return render_template('agregar.html')

@app.route('/eliminar/<int:id>')

def eliminar(id):
    productos = cargar_productos()
    if 0 <= id < len(productos):
        productos.pop(id)
        guardar_productos(productos)
    return redirect(url_for('inicio'))

if __name__ == '__main__':
    app.run(debug=True) 