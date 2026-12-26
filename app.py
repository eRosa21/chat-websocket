from flask import Flask, render_template
from flask_socketio import SocketIO, send

app = Flask(__name__)
socketio = SocketIO(app)


@app.route("/chat", methods=["GET"])
def view_chat():
    return render_template("index.html")

@socketio.on("connect")
def handle_connect():
    print("Cliente conectado")

@socketio.on("disconnect")
def handle_disconnect():
    print("Cliente desconectado")

@socketio.on("message")
def handle_message(message):
    send(message, broadcast=True)  # reenvia para todos os conectados

if __name__ == "__main__":
    socketio.run(app, debug=True)