# Social Media Platform - Backend

A Flask-based REST API for a social media platform with user authentication, posts, comments, likes, and following system.

## Features

- ✅ User authentication (Register/Login with JWT)
- ✅ Create, read, update, delete posts
- ✅ Like/unlike posts
- ✅ Comment on posts
- ✅ Follow/unfollow users
- ✅ User profiles
- ✅ Feed (personalized posts from followed users)
- ✅ Pagination

## Tech Stack

- Python 3.9+
- Flask 2.3.3
- SQLAlchemy ORM
- SQLite (development)
- JWT authentication
- Bcrypt password hashing

## Project Structure

```
backend/
├── app/
│   ├── __init__.py           # Flask app factory
│   ├── models/
│   │   ├── user.py          # User model
│   │   ├── post.py          # Post model
│   │   ├── comment.py       # Comment model
│   │   ├── like.py          # Like model
│   │   └── __init__.py
│   ├── routes/
│   │   ├── auth.py          # Auth endpoints
│   │   ├── posts.py         # Post endpoints
│   │   ├── users.py         # User endpoints
│   │   ├── comments.py      # Comment endpoints
│   │   ├── likes.py         # Like endpoints
│   │   ├── follows.py       # Follow endpoints
│   │   └── __init__.py
│   ├── auth/
│   │   ├── jwt_handler.py   # JWT token management
│   │   └── __init__.py
│   └── schemas/
│       ├── validators.py    # Input validation
│       └── __init__.py
├── migrations/              # Alembic migrations
├── run.py                   # Entry point
├── requirements.txt         # Dependencies
├── .env                     # Environment variables
└── .gitignore              # Git ignore rules
```

## Setup Instructions

### 1. Create Virtual Environment

```bash
cd backend
python -m venv venv
# On Windows
venv\Scripts\activate
# On Linux/Mac
source venv/bin/activate
```

### 2. Install Dependencies

```bash
pip install -r requirements.txt
```

### 3. Configure Environment

Edit `.env`:
```env
DATABASE_URL=sqlite:///socialmedia.db
SECRET_KEY=your-secret-key-change-in-production
PORT=5000
FLASK_ENV=development
```

### 4. Run the Server

```bash
python run.py
```

Server will start at `http://localhost:5000`

## API Endpoints

### Authentication
- `POST /api/auth/register` - Register new user
- `POST /api/auth/login` - Login user
- `GET /api/auth/me` - Get current user (requires token)

### Posts
- `POST /api/posts` - Create post (requires token)
- `GET /api/posts` - Get all posts (paginated)
- `GET /api/posts/<id>` - Get single post
- `GET /api/posts/user/<user_id>` - Get user's posts
- `GET /api/posts/feed` - Get feed from followed users (requires token)
- `PUT /api/posts/<id>` - Update post (requires token)
- `DELETE /api/posts/<id>` - Delete post (requires token)

### Users
- `GET /api/users/<id>` - Get user profile
- `GET /api/users` - Search users
- `PUT /api/users/<id>` - Update user (requires token)
- `GET /api/users/<id>/followers` - Get user's followers
- `GET /api/users/<id>/following` - Get users they follow

### Comments
- `POST /api/comments` - Create comment (requires token)
- `GET /api/comments/<id>` - Get comment
- `GET /api/comments/post/<post_id>` - Get post comments
- `PUT /api/comments/<id>` - Update comment (requires token)
- `DELETE /api/comments/<id>` - Delete comment (requires token)

### Likes
- `POST /api/likes` - Like post (requires token)
- `DELETE /api/likes/<post_id>` - Unlike post (requires token)
- `GET /api/likes/post/<post_id>` - Get post likes
- `GET /api/likes/check?post_id=<id>` - Check if user liked post (requires token)

### Follows
- `POST /api/follows` - Follow user (requires token)
- `DELETE /api/follows/<user_id>` - Unfollow user (requires token)
- `GET /api/follows/check?user_id=<id>` - Check if following user (requires token)

## Example Requests

### Register
```bash
curl -X POST http://localhost:5000/api/auth/register \
  -H "Content-Type: application/json" \
  -d '{
    "username": "john_doe",
    "email": "john@example.com",
    "password": "password123"
  }'
```

### Create Post
```bash
curl -X POST http://localhost:5000/api/posts \
  -H "Content-Type: application/json" \
  -H "Authorization: Bearer <token>" \
  -d '{
    "content": "Hello, world!"
  }'
```

## Database Schema

### Users Table
- `id` - Primary key
- `username` - Unique username
- `email` - Unique email
- `password_hash` - Hashed password
- `created_at` - Creation timestamp
- `updated_at` - Last update timestamp

### Posts Table
- `id` - Primary key
- `content` - Post content
- `user_id` - Foreign key to users
- `created_at` - Creation timestamp
- `updated_at` - Last update timestamp

### Comments Table
- `id` - Primary key
- `content` - Comment content
- `user_id` - Foreign key to users
- `post_id` - Foreign key to posts
- `created_at` - Creation timestamp
- `updated_at` - Last update timestamp

### Likes Table
- `id` - Primary key
- `user_id` - Foreign key to users
- `post_id` - Foreign key to posts
- `created_at` - Creation timestamp
- Unique constraint: (user_id, post_id)

### Followers Table (Junction)
- `follower_id` - Foreign key to users
- `following_id` - Foreign key to users

## Testing

Run some test requests after starting the server:

1. Register a user
2. Login to get a token
3. Create a post using the token
4. Like the post
5. Follow another user
6. Get your personalized feed

## Notes

- All passwords are hashed using bcrypt
- JWT tokens expire after 30 days
- Database uses SQLite for development (easily upgradeable to PostgreSQL for production)
- CORS is enabled for frontend communication
