from flask import Flask, jsonify, request
import requests

app = Flask(__name__)

USUARIOS_URL = "http://localhost:5000"
pedidos = []
contador_id = 1

@app.route("/pedidos", methods=["GET"])
def obtener_pedidos():
    return jsonify(pedidos)

@app.route("/pedidos", methods=["POST"])
def crear_pedido():
    global contador_id
    datos = request.get_json()

    # Aqui es donde un servicio llama a otro por HTTP
    try:
        respuesta = requests.get(f"{USUARIOS_URL}/usuarios/{datos['usuario_id']}")
        if respuesta.status_code == 404:
            return jsonify({"error": "El usuario no existe"}), 404
        usuario = respuesta.json()
    except requests.exceptions.ConnectionError:
        return jsonify({"error": "Servicio de usuarios no disponible"}), 503

    nuevo_pedido = {
        "id":         contador_id,
        "usuario_id": datos["usuario_id"],
        "usuario":    usuario["nombre"],
        "producto":   datos["producto"],
        "cantidad":   datos["cantidad"],
        "estado":     "pendiente"
    }
    pedidos.append(nuevo_pedido)
    contador_id += 1
    return jsonify(nuevo_pedido), 201

if __name__ == "__main__":
    app.run(port=5001, debug=True)