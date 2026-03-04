import jwt
import os
from functools import wraps
from flask import request, jsonify, current_app
from datetime import datetime, timedelta
from app.models import User

def encode_token(user_id):
    """Encode JWT token."""
    try:
        payload = {
            'user_id': user_id,
            'exp': datetime.utcnow() + timedelta(days=30),
            'iat': datetime.utcnow()
        }
        secret = current_app.config.get('SECRET_KEY', 'dev-secret-key-change-in-production')
        return jwt.encode(payload, secret, algorithm='HS256')
    except Exception as e:
        return None

def decode_token(token):
    """Decode JWT token."""
    try:
        secret = current_app.config.get('SECRET_KEY', 'dev-secret-key-change-in-production')
        payload = jwt.decode(token, secret, algorithms=['HS256'])
        return payload['user_id']
    except jwt.ExpiredSignatureError:
        return None
    except jwt.InvalidTokenError:
        return None

def token_required(f):
    """Decorator to protect routes with JWT."""
    @wraps(f)
    def decorated(*args, **kwargs):
        token = None
        
        # Check for token in headers
        if 'Authorization' in request.headers:
            auth_header = request.headers['Authorization']
            try:
                token = auth_header.split(" ")[1]
            except IndexError:
                return jsonify({'message': 'Invalid token format'}), 401
        
        if not token:
            return jsonify({'message': 'Token is missing'}), 401
        
        user_id = decode_token(token)
        if user_id is None:
            return jsonify({'message': 'Invalid or expired token'}), 401
        
        current_user = User.query.get(user_id)
        if not current_user:
            return jsonify({'message': 'User not found'}), 401
        
        return f(current_user, *args, **kwargs)
    
    return decorated
