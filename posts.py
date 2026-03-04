from flask import Blueprint, request, jsonify
from app import db
from app.models import Post, User, Like
from app.schemas.validators import validate_post
from app.auth.jwt_handler import token_required

posts_bp = Blueprint('posts', __name__, url_prefix='/api/posts')

@posts_bp.route('', methods=['POST'])
@token_required
def create_post(current_user):
    """Create a new post."""
    data = request.get_json()
    
    # Validate
    errors = validate_post(data)
    if errors:
        return jsonify({'errors': errors}), 400
    
    # Create post
    post = Post(content=data['content'], user_id=current_user.id)
    db.session.add(post)
    db.session.commit()
    
    return jsonify({
        'message': 'Post created successfully',
        'post': post.to_dict()
    }), 201

@posts_bp.route('/<int:post_id>', methods=['GET'])
def get_post(post_id):
    """Get a single post."""
    post = Post.query.get(post_id)
    
    if not post:
        return jsonify({'error': 'Post not found'}), 404
    
    return jsonify({'post': post.to_dict(include_comments=True)}), 200

@posts_bp.route('', methods=['GET'])
def get_all_posts():
    """Get all posts (paginated)."""
    page = request.args.get('page', 1, type=int)
    per_page = request.args.get('per_page', 10, type=int)
    
    pagination = Post.query.order_by(Post.created_at.desc()).paginate(
        page=page, per_page=per_page, error_out=False
    )
    
    posts = [post.to_dict() for post in pagination.items]
    
    return jsonify({
        'posts': posts,
        'total': pagination.total,
        'pages': pagination.pages,
        'current_page': page
    }), 200

@posts_bp.route('/user/<int:user_id>', methods=['GET'])
def get_user_posts(user_id):
    """Get posts from a specific user."""
    user = User.query.get(user_id)
    
    if not user:
        return jsonify({'error': 'User not found'}), 404
    
    page = request.args.get('page', 1, type=int)
    per_page = request.args.get('per_page', 10, type=int)
    
    pagination = Post.query.filter_by(user_id=user_id).order_by(
        Post.created_at.desc()
    ).paginate(page=page, per_page=per_page, error_out=False)
    
    posts = [post.to_dict() for post in pagination.items]
    
    return jsonify({
        'posts': posts,
        'total': pagination.total,
        'pages': pagination.pages,
        'current_page': page
    }), 200

@posts_bp.route('/<int:post_id>', methods=['PUT'])
@token_required
def update_post(current_user, post_id):
    """Update a post."""
    post = Post.query.get(post_id)
    
    if not post:
        return jsonify({'error': 'Post not found'}), 404
    
    if post.user_id != current_user.id:
        return jsonify({'error': 'Unauthorized'}), 403
    
    data = request.get_json()
    
    errors = validate_post(data)
    if errors:
        return jsonify({'errors': errors}), 400
    
    post.content = data['content']
    db.session.commit()
    
    return jsonify({
        'message': 'Post updated successfully',
        'post': post.to_dict()
    }), 200

@posts_bp.route('/<int:post_id>', methods=['DELETE'])
@token_required
def delete_post(current_user, post_id):
    """Delete a post."""
    post = Post.query.get(post_id)
    
    if not post:
        return jsonify({'error': 'Post not found'}), 404
    
    if post.user_id != current_user.id:
        return jsonify({'error': 'Unauthorized'}), 403
    
    db.session.delete(post)
    db.session.commit()
    
    return jsonify({'message': 'Post deleted successfully'}), 200

@posts_bp.route('/feed', methods=['GET'])
@token_required
def get_feed(current_user):
    """Get feed of posts from followed users."""
    page = request.args.get('page', 1, type=int)
    per_page = request.args.get('per_page', 10, type=int)
    
    # Get IDs of users being followed
    following_ids = [user.id for user in current_user.following]
    following_ids.append(current_user.id)  # Include own posts
    
    # Get posts from followed users
    pagination = Post.query.filter(
        Post.user_id.in_(following_ids)
    ).order_by(Post.created_at.desc()).paginate(
        page=page, per_page=per_page, error_out=False
    )
    
    posts = [post.to_dict() for post in pagination.items]
    
    return jsonify({
        'posts': posts,
        'total': pagination.total,
        'pages': pagination.pages,
        'current_page': page
    }), 200
