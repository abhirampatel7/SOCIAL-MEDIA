# Validation schemas
def validate_register(data):
    """Validate registration data."""
    errors = {}
    
    if not data.get('username'):
        errors['username'] = 'Username is required'
    elif len(data['username']) < 3:
        errors['username'] = 'Username must be at least 3 characters'
    
    if not data.get('email'):
        errors['email'] = 'Email is required'
    elif '@' not in data['email']:
        errors['email'] = 'Invalid email format'
    
    if not data.get('password'):
        errors['password'] = 'Password is required'
    elif len(data['password']) < 6:
        errors['password'] = 'Password must be at least 6 characters'
    
    return errors

def validate_login(data):
    """Validate login data."""
    errors = {}
    
    if not data.get('email'):
        errors['email'] = 'Email is required'
    
    if not data.get('password'):
        errors['password'] = 'Password is required'
    
    return errors

def validate_post(data):
    """Validate post data."""
    errors = {}
    
    if not data.get('content'):
        errors['content'] = 'Content is required'
    elif len(data['content']) > 5000:
        errors['content'] = 'Content cannot exceed 5000 characters'
    
    return errors

def validate_comment(data):
    """Validate comment data."""
    errors = {}
    
    if not data.get('content'):
        errors['content'] = 'Content is required'
    elif len(data['content']) > 1000:
        errors['content'] = 'Content cannot exceed 1000 characters'
    
    return errors
