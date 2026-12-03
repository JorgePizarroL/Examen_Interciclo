from flask import Flask, request, jsonify

app = Flask(__name__)

@app.post('/calcular')
def calcular():
    datos = request.get_json()
    return jsonify(subtotal=datos['cantidad'] * datos['precio'])

app.run(host='0.0.0.0', port=5001)

