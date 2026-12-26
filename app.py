from flask import Flask,request, jsonify
from flask_socketio import SocketIO 
from datetime import datetime, timedelta

app = Flask(__name__)

SocketIO = SocketIO(app)

    

@socketio.on('connect')
def handle_connect():
    return "Client connected to the server"

@socketio.on('disconnect')
def handle_disconnect():
    return "Client disconnect from the server"

if __name__ == "__main__":
    socketio.run(debug=True, app)