from flask import Blueprint, request, jsonify, session
from db import connection
from werkzeug.security import generate_password_hash, check_password_hash

routes = Blueprint('routes', __name__)

# CORS helper functions
def _build_cors_preflight_response():
    response = jsonify()
    response.headers.add("Access-Control-Allow-Origin", "http://192.168.100.189:5000")
    response.headers.add("Access-Control-Allow-Headers", "Content-Type")
    response.headers.add("Access-Control-Allow-Methods", "GET, POST, OPTIONS")
    response.headers.add("Access-Control-Allow-Credentials", "true")
    return response

def _corsify_actual_response(response):
    response.headers.add("Access-Control-Allow-Origin", "http://192.168.100.189:5000")
    response.headers.add("Access-Control-Allow-Credentials", "true")
    return response

@routes.route('/signup', methods=['POST', 'OPTIONS'])
def signup():
    if request.method == 'OPTIONS':
        return _build_cors_preflight_response()
    
    try:
        data = request.get_json()
        email = data['email']
        password = data['password']
        
        with connection.cursor() as cursor:
            cursor.execute(
                "INSERT INTO users (email, password) VALUES (%s, %s)",
                (email, generate_password_hash(password))
            )
        connection.commit()
        return _corsify_actual_response(jsonify({'message': 'User created successfully'})), 201
        
    except Exception as e:
        return _corsify_actual_response(jsonify({'error': 'Registration failed'})), 400

@routes.route('/login', methods=['POST', 'OPTIONS'])
def login():
    if request.method == 'OPTIONS':
        return _build_cors_preflight_response()
        
    try:
        data = request.get_json()
        email = data['email']
        password = data['password']

        with connection.cursor() as cursor:
            cursor.execute("SELECT id, email, password FROM users WHERE email = %s", (email,))
            user = cursor.fetchone()
            
            if user and check_password_hash(user['password'], password):
                session['user_id'] = user['id']
                session.permanent = True
                return _corsify_actual_response(jsonify({
                    'message': 'Login successful',
                    'user_id': user['id']
                })), 200
                
        return _corsify_actual_response(jsonify({'error': 'Invalid email or password'})), 401
        
    except Exception as e:
        return _corsify_actual_response(jsonify({'error': 'Login failed'})), 500

@routes.route('/logout', methods=['POST', 'OPTIONS'])
def logout():
    if request.method == 'OPTIONS':
        return _build_cors_preflight_response()
        
    session.clear()
    return _corsify_actual_response(jsonify({'message': 'Logged out successfully'})), 200

@routes.route('/notes', methods=['GET', 'POST', 'OPTIONS'])
def notes():
    if request.method == 'OPTIONS':
        return _build_cors_preflight_response()
        
    if 'user_id' not in session:
        return _corsify_actual_response(jsonify({'error': 'Unauthorized'})), 401
        
    try:
        if request.method == 'POST':
            content = request.json.get('content')
            if not content:
                return _corsify_actual_response(jsonify({'error': 'Content is required'})), 400
                
            with connection.cursor() as cursor:
                cursor.execute(
                    "INSERT INTO notes (user_id, content) VALUES (%s, %s)",
                    (session['user_id'], content)
                )
            connection.commit()
            return _corsify_actual_response(jsonify({'message': 'Note created successfully'})), 201
            
        else:  # GET
            with connection.cursor() as cursor:
                cursor.execute(
                    "SELECT id, content FROM notes WHERE user_id = %s",
                    (session['user_id'],)
                )
                notes = cursor.fetchall()
            return _corsify_actual_response(jsonify(notes)), 200
            
    except Exception as e:
        return _corsify_actual_response(jsonify({'error': 'Operation failed'})), 500