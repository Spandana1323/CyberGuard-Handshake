CyberGuard Handshake

Live Demo

"Open CyberGuard Handshake Application" (https://spandana1323.github.io/CyberGuard-Handshake/web/cyberguard_handshake_app.html)

Secure Identity Verification Simulator

Project Overview

CyberGuard Handshake is a prototype that demonstrates a client-server identity verification workflow through a five-stage handshake simulation, SHA-256 hashing, backend communication, and secure token verification.

The project combines a web-based frontend with a Python Flask backend to demonstrate basic authentication concepts.

Problem Statement

Applications need reliable ways to verify client identities before allowing communication between clients and servers.

CyberGuard Handshake demonstrates the basic stages of an identity verification workflow and introduces cryptographic hashing and token-based verification.

Objectives

- Demonstrate a five-stage handshake workflow.
- Establish communication between frontend and backend.
- Demonstrate SHA-256 hashing.
- Generate and verify authentication tokens.
- Validate client identity through an API.

Key Features

- Five-stage handshake simulation.
- Client connection initiation.
- Challenge generation demonstration.
- Identity verification simulation.
- Limited permission delegation demonstration.
- Transaction receipt simulation.
- SHA-256 hashing using Web Crypto API.
- Flask backend health check.
- Client-server handshake API.
- Secure token generation.
- Token hash generation and verification.
- Reset functionality.

Technologies Used

Frontend

- HTML5
- CSS3
- JavaScript
- Web Crypto API

Backend

- Python
- Flask
- Flask-CORS
- SHA-256
- HMAC

Development Tools

- Visual Studio Code
- Git
- GitHub

System Architecture

        User
         |
         v
   HTML / CSS / JavaScript
         |
         v
      API Requests
         |
         v
    Python Flask Backend
         |
         v
   Authentication Module
         |
         v
 Token Generation / Verification

Project Structure

CyberGuard-Handshake/
|
|-- backend/
|   |-- app.py
|   |-- security/
|       |-- auth.py
|       |-- __init__.py
|
|-- docs/
|   |-- protocol_spec.md
|
|-- web/
|   |-- cyberguard_handshake_app.html
|
|-- pitch/
|   |-- cyberguard_handshake_slides.pdf
|
|-- README.md

Installation and Execution

1. Clone the repository

git clone https://github.com/Spandana1323/CyberGuard-Handshake.git

2. Open the project

cd CyberGuard-Handshake

3. Install dependencies

pip install Flask Flask-Cors

4. Start the backend

cd backend
python app.py

The backend runs locally at:

"http://127.0.0.1:5000"

5. Open the frontend

Open "web/cyberguard_handshake_app.html" in your browser while the backend is running.

API Endpoints

Endpoint| Method| Purpose
"/health"| GET| Backend health check
"/handshake"| POST| Client validation
"/protocol"| GET| Protocol information
"/generate-token"| POST| Token generation
"/verify-token"| POST| Token verification

Testing Results

Test| Result
SHA-256 hash demo| Passed
Backend connection| Passed
Handshake API| Passed
Token generation| Passed
Token verification| Passed

Current Project Status

Working prototype completed and tested locally.

The five-stage handshake animation is simulated. The SHA-256 feature demonstrates hashing, and the Flask backend provides token generation and verification endpoints.

Future Enhancements

- Deploy the backend to a secure hosting platform.
- Implement a complete challenge-response authentication protocol.
- Add user authentication and access control.
- Improve transaction logging.
- Add automated API testing.
- Implement production-grade security practices.

Disclaimer

CyberGuard Handshake is an educational prototype. It demonstrates selected authentication and cryptographic concepts and is not intended for production security use.

Author

Spandana

GitHub: "Spandana1323" (https://github.com/Spandana1323)

---

CyberGuard Handshake — Demonstrating Secure Identity Verification Concepts.