from flask import Flask, jsonify

app = Flask(__name__)

@app.route("/")
def home():
    return jsonify({
        "name": "My Flask API",
        "status": "online"
    })

@app.route("/health")
def health():
    return jsonify({
        "success": True,
        "message": "API is running"
    })

if __name__ == "__main__":
    app.run()