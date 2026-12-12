from flask import Flask, jsonify, request
from flask_cors import CORS
from security.auth import generate_token,hash_token, verify_token

app = Flask(__name__)
CORS(app)

@app.route("/")
def home():
    return jsonify({
        "message": "CyberGuard Handshake API is running!",
        "status": "success"
    })

@app.route("/health")
def health():
    return jsonify({
        "status": "healthy",
        "project": "CyberGuard Handshake"
    })

@app.route("/handshake", methods=["POST"])
def handshake():
    data = request.get_json(silent=True) or {}
    client_id = data.get("client_id")

    if not isinstance(client_id, str) or not client_id.strip():
        return jsonify({
            "status": "failed",
            "message": "Valid client ID is required"
        }), 400

    return jsonify({
        "project": "CyberGuard Handshake",
        "status": "successful",
        "client_id": client_id,
        "message": "Client validation successful",
        "protocol_version": "1.0"
    })

@app.route("/protocol")
def protocol():
    return jsonify({
        "protocol_name": "CyberGuard Handshake",
        "version": "1.0",
        "purpose": "Secure client-server communication",
        "status": "active"
    })

@app.route("/generate-token", methods=["POST"])
def create_token():
    token = generate_token()
    token_hash = hash_token(token)

    return jsonify({
        "status": "success",
        "message": "Token generated successfully",
        "token": token,
        "token_hash": token_hash
    })

@app.route("/verify-token", methods=["POST"])
def check_token():
    data = request.get_json(silent=True) or {}
    token = data.get("token")
    stored_hash = data.get("token_hash")

    if not isinstance(token, str) or not isinstance(stored_hash, str):
        return jsonify({
            "status": "failed",
            "message": "Token and token hash are required"
        }), 400

    if verify_token(token, stored_hash):
        return jsonify({
            "status": "success",
            "message": "Token verification successful"
        })

    return jsonify({
        "status": "failed",
        "message": "Invalid token"
    }), 401


if __name__ == "__main__":
    app.run(debug=True)
