from flask import Flask, request, jsonify
from flask_cors import CORS

app = Flask(__name__)
CORS(app)

data_store = []

@app.route("/")
def home():
    return "Server Running ✅"

@app.route("/save", methods=["POST"])
def save():
    data = request.json
    data_store.append(data)
    print(data)
    return jsonify({"status":"saved"})

@app.route("/data")
def data():
    return jsonify(data_store)

app.run(debug=True)