from flask import Blueprint, request, jsonify
from app import db
from app.models import User
from app.auth.jwt_handler import token_required

users_bp = Blueprint('users', __name__, url_prefix='/api/users')

@users_bp.route('/<int:user_id>', methods=['GET'])
def get_user(user_id):
    """Get user profile."""
    user = User.query.get(user_id)
    
    if not user:
        return jsonify({'error': 'User not found'}), 404
    
    user_data = user.to_dict()
    user_data['followers'] = [follower.to_dict() for follower in user.followers]
    user_data['following'] = [following.to_dict() for following in user.following]
    
    return jsonify({'user': user_data}), 200

@users_bp.route('', methods=['GET'])
def search_users():
    """Search users by username."""
    query = request.args.get('q', '', type=str)
    page = request.args.get('page', 1, type=int)
    per_page = request.args.get('per_page', 10, type=int)
    
    if not query:
        return jsonify({'error': 'Search query is required'}), 400
    
    pagination = User.query.filter(
        User.username.ilike(f'%{query}%')
    ).paginate(page=page, per_page=per_page, error_out=False)
    
    users = [user.to_dict() for user in pagination.items]
    
    return jsonify({
        'users': users,
        'total': pagination.total,
        'pages': pagination.pages,
        'current_page': page
    }), 200

@users_bp.route('/<int:user_id>', methods=['PUT'])
@token_required
def update_user(current_user, user_id):
    """Update user profile."""
    if current_user.id != user_id:
        return jsonify({'error': 'Unauthorized'}), 403
    
    user = User.query.get(user_id)
    
    if not user:
        return jsonify({'error': 'User not found'}), 404
    
    data = request.get_json()
    
    # Update fields
    if 'username' in data:
        # Check if username is unique
        existing = User.query.filter_by(username=data['username']).first()
        if existing and existing.id != user_id:
            return jsonify({'error': 'Username already taken'}), 409
        user.username = data['username']
    
    if 'email' in data:
        # Check if email is unique
        existing = User.query.filter_by(email=data['email']).first()
        if existing and existing.id != user_id:
            return jsonify({'error': 'Email already in use'}), 409
        user.email = data['email']
    
    db.session.commit()
    
    return jsonify({
        'message': 'User updated successfully',
        'user': user.to_dict()
    }), 200

@users_bp.route('/<int:user_id>/followers', methods=['GET'])
def get_followers(user_id):
    """Get user's followers."""
    user = User.query.get(user_id)
    
    if not user:
        return jsonify({'error': 'User not found'}), 404
    
    followers = [follower.to_dict() for follower in user.followers]
    
    return jsonify({
        'user_id': user_id,
        'followers': followers,
        'count': len(followers)
    }), 200

@users_bp.route('/<int:user_id>/following', methods=['GET'])
def get_following(user_id):
    """Get users that user is following."""
    user = User.query.get(user_id)
    
    if not user:
        return jsonify({'error': 'User not found'}), 404
    
    following = [f.to_dict() for f in user.following]
    
    return jsonify({
        'user_id': user_id,
        'following': following,
        'count': len(following)
    }), 200
