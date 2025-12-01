# Django Photo Gallery API

A Django REST Framework API for managing photos with JWT authentication.

## Features

- User registration and authentication with JWT
- Photo upload and management
- ViewSets for RESTful API endpoints
- Access token lifetime: 60 minutes
- Refresh token lifetime: 1 day

## Setup

1. Install dependencies:
```bash
uv sync
```

2. Run migrations:
```bash
uv run python manage.py migrate
```

3. Create a superuser:
```bash
uv run python manage.py createsuperuser
```

4. Run the development server:
```bash
uv run python manage.py runserver
```

## API Endpoints


### Authentication
- `POST /api/token/` - Obtain JWT token pair (access & refresh)
  - Body: `{ "login": "username_or_email", "password": "your_password" }`
- `POST /api/token/refresh/` - Refresh access token

### Password Reset
- `POST /api/password-reset/` - Request password reset code
  - Body: `{ "email": "user@example.com" }`
- `POST /api/password-reset/confirm/` - Confirm reset with code and set new password
  - Body: `{ "email": "user@example.com", "code": "123456", "new_password": "newpass123" }`

### Users
- `POST /api/users/` - Register new user (public)
- `GET /api/users/me/` - Get current user profile (authenticated)
- `GET /api/users/` - List all users (authenticated)
- `GET /api/users/{id}/` - Get user details (authenticated)

### Photos
- `GET /api/photos/` - List all photos
- `POST /api/photos/` - Upload a new photo
- `GET /api/photos/{id}/` - Get photo details
- `PUT /api/photos/{id}/` - Update photo
- `DELETE /api/photos/{id}/` - Delete photo
- `GET /api/photos/my_photos/` - Get current user's photos

## Example Usage

### Register a new user
```bash
curl -X POST http://localhost:8000/api/users/ \
  -H "Content-Type: application/json" \
  -d '{"username": "testuser", "email": "test@example.com", "password": "testpass123"}'
```

### Get JWT tokens
```bash
curl -X POST http://localhost:8000/api/token/ \
  -H "Content-Type: application/json" \
  -d '{"username": "testuser", "password": "testpass123"}'
```

### Upload a photo
```bash
curl -X POST http://localhost:8000/api/photos/ \
  -H "Authorization: Bearer <access_token>" \
  -F "title=My Photo" \
  -F "description=A beautiful photo" \
  -F "image=@/path/to/photo.jpg"
```

### List photos
```bash
curl -X GET http://localhost:8000/api/photos/ \
  -H "Authorization: Bearer <access_token>"
```

## Project Structure

```
django-photo-gallery/
├── config/              # Project settings
│   ├── settings.py
│   ├── urls.py
│   └── wsgi.py
├── photos/              # Photos app
│   ├── models.py        # Photo model
│   ├── serializers.py   # DRF serializers
│   ├── views.py         # ViewSets
│   ├── urls.py          # App URLs
│   └── admin.py         # Admin configuration
├── media/               # Uploaded photos
├── manage.py
└── pyproject.toml       # UV dependencies
```

## Technologies Used

- Django 5.2
- Django REST Framework 3.16
- Simple JWT 5.5
- Pillow 12.0
- UV package manager
