from flask import Flask, request
import os
import socket

app = Flask(__name__)

@app.route("/")
def home():
    ip = request.host.split(':')[0]
    port = request.host.split(':')[1] if ':' in request.host else "8000"
    env = os.environ.get("FLASK_ENV", "production")
    return f"""
    <h2>Server Info Dashboard</h2>
    <p><b>IP Address:</b> {ip}</p>
    <p><b>Port:</b> {port}</p>
    <p><b>Environment:</b> {env}</p>
    <hr>
    """

@app.route("/status")
def status():
    debug_mode = app.debug
    return "<b>Running in Debug Mode</b>" if debug_mode else "<b>Production Mode</b>"

if __name__ == "__main__":
    app.run(debug=True, port=8000)


# flask run --port=8000
