from flask import Blueprint, request, jsonify
from app import db
from app.models import User
from app.auth.jwt_handler import token_required

follows_bp = Blueprint('follows', __name__, url_prefix='/api/follows')

@follows_bp.route('', methods=['POST'])
@token_required
def follow_user(current_user):
    """Follow a user."""
    data = request.get_json()
    user_id = data.get('user_id')
    
    if not user_id:
        return jsonify({'error': 'user_id is required'}), 400
    
    if current_user.id == user_id:
        return jsonify({'error': 'Cannot follow yourself'}), 400
    
    user_to_follow = User.query.get(user_id)
    if not user_to_follow:
        return jsonify({'error': 'User not found'}), 404
    
    # Check if already following
    if user_to_follow in current_user.following:
        return jsonify({'error': 'Already following this user'}), 409
    
    # Add follow
    current_user.following.append(user_to_follow)
    db.session.commit()
    
    return jsonify({
        'message': 'User followed successfully',
        'following': user_to_follow.to_dict()
    }), 201

@follows_bp.route('/<int:user_id>', methods=['DELETE'])
@token_required
def unfollow_user(current_user, user_id):
    """Unfollow a user."""
    user_to_unfollow = User.query.get(user_id)
    if not user_to_unfollow:
        return jsonify({'error': 'User not found'}), 404
    
    if user_to_unfollow not in current_user.following:
        return jsonify({'error': 'Not following this user'}), 404
    
    current_user.following.remove(user_to_unfollow)
    db.session.commit()
    
    return jsonify({'message': 'User unfollowed successfully'}), 200

@follows_bp.route('/check', methods=['GET'])
@token_required
def check_following(current_user):
    """Check if following a user."""
    user_id = request.args.get('user_id', type=int)
    
    if not user_id:
        return jsonify({'error': 'user_id is required'}), 400
    
    user = User.query.get(user_id)
    if not user:
        return jsonify({'error': 'User not found'}), 404
    
    is_following = user in current_user.following
    
    return jsonify({'following': is_following}), 200
