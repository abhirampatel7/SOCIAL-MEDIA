from flask import Blueprint, request, jsonify
from app import db
from app.models import Comment, Post, User
from app.schemas.validators import validate_comment
from app.auth.jwt_handler import token_required

comments_bp = Blueprint('comments', __name__, url_prefix='/api/comments')

@comments_bp.route('', methods=['POST'])
@token_required
def create_comment(current_user):
    """Create a new comment."""
    data = request.get_json()
    
    # Validate
    errors = validate_comment(data)
    if errors:
        return jsonify({'errors': errors}), 400
    
    # Check post exists
    post = Post.query.get(data.get('post_id'))
    if not post:
        return jsonify({'error': 'Post not found'}), 404
    
    # Create comment
    comment = Comment(
        content=data['content'],
        user_id=current_user.id,
        post_id=data['post_id']
    )
    db.session.add(comment)
    db.session.commit()
    
    return jsonify({
        'message': 'Comment created successfully',
        'comment': comment.to_dict()
    }), 201

@comments_bp.route('/<int:comment_id>', methods=['GET'])
def get_comment(comment_id):
    """Get a single comment."""
    comment = Comment.query.get(comment_id)
    
    if not comment:
        return jsonify({'error': 'Comment not found'}), 404
    
    return jsonify({'comment': comment.to_dict()}), 200

@comments_bp.route('/post/<int:post_id>', methods=['GET'])
def get_post_comments(post_id):
    """Get all comments for a post."""
    post = Post.query.get(post_id)
    
    if not post:
        return jsonify({'error': 'Post not found'}), 404
    
    page = request.args.get('page', 1, type=int)
    per_page = request.args.get('per_page', 10, type=int)
    
    pagination = Comment.query.filter_by(post_id=post_id).order_by(
        Comment.created_at.desc()
    ).paginate(page=page, per_page=per_page, error_out=False)
    
    comments = [comment.to_dict() for comment in pagination.items]
    
    return jsonify({
        'comments': comments,
        'total': pagination.total,
        'pages': pagination.pages,
        'current_page': page
    }), 200

@comments_bp.route('/<int:comment_id>', methods=['PUT'])
@token_required
def update_comment(current_user, comment_id):
    """Update a comment."""
    comment = Comment.query.get(comment_id)
    
    if not comment:
        return jsonify({'error': 'Comment not found'}), 404
    
    if comment.user_id != current_user.id:
        return jsonify({'error': 'Unauthorized'}), 403
    
    data = request.get_json()
    
    errors = validate_comment(data)
    if errors:
        return jsonify({'errors': errors}), 400
    
    comment.content = data['content']
    db.session.commit()
    
    return jsonify({
        'message': 'Comment updated successfully',
        'comment': comment.to_dict()
    }), 200

@comments_bp.route('/<int:comment_id>', methods=['DELETE'])
@token_required
def delete_comment(current_user, comment_id):
    """Delete a comment."""
    comment = Comment.query.get(comment_id)
    
    if not comment:
        return jsonify({'error': 'Comment not found'}), 404
    
    if comment.user_id != current_user.id:
        return jsonify({'error': 'Unauthorized'}), 403
    
    db.session.delete(comment)
    db.session.commit()
    
    return jsonify({'message': 'Comment deleted successfully'}), 200
