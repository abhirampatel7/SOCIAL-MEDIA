from flask import Blueprint, request, jsonify
from sqlalchemy.exc import IntegrityError
from app import db
from app.models import Like, Post
from app.auth.jwt_handler import token_required

likes_bp = Blueprint('likes', __name__, url_prefix='/api/likes')

@likes_bp.route('', methods=['POST'])
@token_required
def like_post(current_user):
    """Like a post."""
    data = request.get_json()
    post_id = data.get('post_id')
    
    # Check post exists
    post = Post.query.get(post_id)
    if not post:
        return jsonify({'error': 'Post not found'}), 404
    
    # Check if already liked
    existing_like = Like.query.filter_by(
        user_id=current_user.id,
        post_id=post_id
    ).first()
    
    if existing_like:
        return jsonify({'error': 'Post already liked'}), 409
    
    # Create like
    like = Like(user_id=current_user.id, post_id=post_id)
    db.session.add(like)
    db.session.commit()
    
    return jsonify({
        'message': 'Post liked successfully',
        'like': like.to_dict()
    }), 201

@likes_bp.route('/<int:post_id>', methods=['DELETE'])
@token_required
def unlike_post(current_user, post_id):
    """Unlike a post."""
    like = Like.query.filter_by(
        user_id=current_user.id,
        post_id=post_id
    ).first()
    
    if not like:
        return jsonify({'error': 'Like not found'}), 404
    
    db.session.delete(like)
    db.session.commit()
    
    return jsonify({'message': 'Post unliked successfully'}), 200

@likes_bp.route('/post/<int:post_id>', methods=['GET'])
def get_post_likes(post_id):
    """Get likes for a post."""
    post = Post.query.get(post_id)
    if not post:
        return jsonify({'error': 'Post not found'}), 404
    
    page = request.args.get('page', 1, type=int)
    per_page = request.args.get('per_page', 10, type=int)
    
    pagination = Like.query.filter_by(post_id=post_id).paginate(
        page=page, per_page=per_page, error_out=False
    )
    
    likes = [like.to_dict() for like in pagination.items]
    
    return jsonify({
        'post_id': post_id,
        'likes': likes,
        'total': pagination.total,
        'pages': pagination.pages,
        'current_page': page
    }), 200

@likes_bp.route('/check', methods=['GET'])
@token_required
def check_liked(current_user):
    """Check if user has liked a post."""
    post_id = request.args.get('post_id', type=int)
    
    if not post_id:
        return jsonify({'error': 'post_id is required'}), 400
    
    like = Like.query.filter_by(
        user_id=current_user.id,
        post_id=post_id
    ).first()
    
    return jsonify({'liked': like is not None}), 200
