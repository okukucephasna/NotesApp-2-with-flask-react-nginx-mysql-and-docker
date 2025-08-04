from flask import Flask, send_from_directory, session
from flask_cors import CORS
from routes import routes
from models import create_tables
from datetime import timedelta
import os

# ✅ Path to frontend build
FRONTEND_BUILD_PATH = os.path.abspath(
    os.path.join(os.path.dirname(__file__), '..', 'frontend', 'build')
)

app = Flask(__name__, static_folder=FRONTEND_BUILD_PATH, static_url_path='/')

# 🔥 Improved Session Configuration
app.secret_key = os.environ.get('SECRET_KEY') or 'dev-secret-key-123'  # Better secret key handling
app.permanent_session_lifetime = timedelta(days=1)
app.config.update(
    SESSION_COOKIE_SAMESITE='Lax',  # 'None' if cross-site and HTTPS
    SESSION_COOKIE_SECURE=False,    # True in production
    SESSION_COOKIE_HTTPONLY=True,   # Prevent client-side JS access
    SESSION_REFRESH_EACH_REQUEST=True  # Extend session on each request
)

# 🔥 Enhanced CORS Configuration
CORS(
    app,
    supports_credentials=True,
    origins=[
        "http://localhost:3000",
        "http://127.0.0.1:3000",
        "http://192.168.100.189:5000",  # Add your frontend IP here
        "http://localhost:5000"
    ],
    methods=["GET", "POST", "PUT", "DELETE", "OPTIONS"],
    allow_headers=["Content-Type", "Authorization"]
)

# ✅ Register routes after CORS
app.register_blueprint(routes)

# ✅ Serve React app
@app.route('/')
def serve():
    return send_from_directory(app.static_folder, 'index.html')

# ✅ Catch-all for client-side routing
@app.errorhandler(404)
def not_found(e):
    return send_from_directory(app.static_folder, 'index.html')

# 🔥 Add session test endpoint for debugging
@app.route('/api/check_session')
def check_session():
    return {'logged_in': 'user_id' in session, 'user_id': session.get('user_id')}

if __name__ == '__main__':
    create_tables()
    app.run(debug=True, host='0.0.0.0', port=5000)  # Explicit host/port