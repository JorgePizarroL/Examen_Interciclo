from flask import Flask, request, jsonify
import requests

app = Flask(__name__)

@app.get('/pedido')
def pedido():
    datos = {
        'cantidad': float(request.args['cantidad']),
        'precio': float(request.args['precio'])
    }
    respuesta = requests.post('http://procesador:5001/calcular', json=datos, timeout=5)
    return jsonify(respuesta.json()), respuesta.status_code

app.run(host='0.0.0.0', port=5000)
