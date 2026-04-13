from flask import Flask, jsonify

app = Flask(__name__)

usuarios = [
    {"id": 1, "nombre": "Ana García",    "email": "ana@ejemplo.com"},
    {"id": 2, "nombre": "Luis Martínez", "email": "luis@ejemplo.com"},
    {"id": 3, "nombre": "María López",   "email": "maria@ejemplo.com"},
]

@app.route("/usuarios", methods=["GET"])
def obtener_todos():
    return jsonify(usuarios)

@app.route("/usuarios/<int:user_id>", methods=["GET"])
def obtener_usuario(user_id):
    usuario = next((u for u in usuarios if u["id"] == user_id), None)
    if usuario:
        return jsonify(usuario)
    return jsonify({"error": "Usuario no encontrado"}), 404

if __name__ == "__main__":
    app.run(port=5000, debug=True)