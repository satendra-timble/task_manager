# Task Manager API - Django REST Framework

A production-ready RESTful API for task management with JWT authentication, role-based permissions, filtering, pagination, and comprehensive Swagger documentation.

## 🚀 Features

### Authentication & Authorization
- ✅ JWT token-based authentication
- ✅ User registration and login
- ✅ Token refresh functionality
- ✅ Password change
- ✅ Role-based permissions (Admin & User)

### Task Management
- ✅ Complete CRUD operations (Create, Read, Update, Delete)
- ✅ Pagination (10 items per page, customizable)
- ✅ **Filtering by completion status** (configured in views)
- ✅ **Search in title and description** (configured in views)
- ✅ **Sorting/Ordering** by multiple fields (configured in views)
- ✅ Custom actions (mark_complete, mark_incomplete)
- ✅ Separate endpoints for completed and pending tasks

### API Documentation
- ✅ **Swagger UI** at `/api/docs/`
- ✅ **ReDoc** at `/api/redoc/`
- ✅ OpenAPI 3.0 schema
- ✅ Interactive API testing
- ✅ Comprehensive endpoint descriptions

### Code Quality & Testing
- ✅ Comprehensive unit tests
- ✅ Clean architecture
- ✅ Database optimization with indexes
- ✅ Query optimization (select_related)

## 📁 Project Structure
```
task_manager/
├── task_manager/          # Main project directory
│   ├── __init__.py
│   ├── settings.py       # Django settings
│   ├── urls.py           # URL configuration
│   ├── wsgi.py
│   └── asgi.py
├── users/                 # User management app
│   ├── models.py         # User model with roles
│   ├── serializers.py    # User serializers
│   ├── views.py          # Auth & user views
│   ├── permissions.py    # Custom permissions
│   └── admin.py
├── tasks/                 # Task management app
│   ├── models.py         # Task model
│   ├── serializers.py    # Task serializers
│   ├── views.py          # Task views (FILTERING IN VIEWS)
│   ├── permissions.py    # Task permissions
│   └── admin.py
├── tests/                 # Test files
│   ├── test_tasks.py
│   └── test_users.py
├── manage.py
├── requirements.txt
├── .env.example
└── README.md
```

## 🛠️ Installation

### 1. Clone the repository
```bash
git clone <repository-url>
cd task_manager
```

### 2. Create virtual environment
```bash
python -m venv venv

# Activate on Linux/Mac
source venv/bin/activate

# Activate on Windows
venv\Scripts\activate
```

### 3. Install dependencies
```bash
pip install -r requirements.txt
```

### 4. Environment setup
```bash
cp .env.example .env
# Edit .env with your configuration
```

### 5. Run migrations
```bash
python manage.py makemigrations
python manage.py migrate
```

### 6. Create superuser (Admin)
```bash
python manage.py createsuperuser
# Enter email, username, and password
```

### 7. Run development server
```bash
python manage.py runserver
```

### 8. Access the application
- **Swagger Documentation**: http://localhost:8000/api/docs/
- **ReDoc Documentation**: http://localhost:8000/api/redoc/
- **Admin Panel**: http://localhost:8000/admin/
- **API Base URL**: http://localhost:8000/api/

## 📡 API Endpoints

### Authentication
| Method | Endpoint | Description |
|--------|----------|-------------|
| POST | `/api/auth/register/` | Register new user |
| POST | `/api/auth/login/` | Login and get JWT tokens |
| POST | `/api/auth/refresh/` | Refresh access token |

### Users
| Method | Endpoint | Description |
|--------|----------|-------------|
| GET | `/api/users/me/` | Get current user profile |
| PUT/PATCH | `/api/users/me/` | Update current user profile |
| POST | `/api/users/change_password/` | Change password |
| GET | `/api/users/` | List all users (Admin only) |
| GET | `/api/users/{id}/` | Get user details |

### Tasks
| Method | Endpoint | Description |
|--------|----------|-------------|
| GET | `/api/tasks/` | List all tasks (with filters) |
| POST | `/api/tasks/` | Create new task |
| GET | `/api/tasks/{id}/` | Get specific task |
| PUT | `/api/tasks/{id}/` | Update task (full) |
| PATCH | `/api/tasks/{id}/` | Update task (partial) |
| DELETE | `/api/tasks/{id}/` | Delete task |
| GET | `/api/tasks/completed/` | Get completed tasks |
| GET | `/api/tasks/pending/` | Get pending tasks |
| POST | `/api/tasks/{id}/mark_complete/` | Mark as complete |
| POST | `/api/tasks/{id}/mark_incomplete/` | Mark as incomplete |

## 🔍 Filtering, Search & Ordering

All filtering is configured in `tasks/views.py` (NO separate filters.py file):

### Filter by completion status
```bash
GET /api/tasks/?completed=true
GET /api/tasks/?completed=false
```

### Search in title and description
```bash
GET /api/tasks/?search=meeting
GET /api/tasks/?search=urgent
```

### Ordering/Sorting
```bash
GET /api/tasks/?ordering=-created_at    # Newest first (default)
GET /api/tasks/?ordering=created_at     # Oldest first
GET /api/tasks/?ordering=title          # Alphabetical
GET /api/tasks/?ordering=-updated_at    # Recently updated
```

### Combining filters
```bash
GET /api/tasks/?completed=false&search=urgent&ordering=-created_at
```

### Pagination
```bash
GET /api/tasks/?page=2
GET /api/tasks/?page=3&completed=true
```

## 📝 Usage Examples

### 1. Register a new user
```bash
curl -X POST http://localhost:8000/api/auth/register/ \
  -H "Content-Type: application/json" \
  -d '{
    "email": "john@example.com",
    "username": "johndoe",
    "first_name": "John",
    "last_name": "Doe",
    "password": "SecurePass123!",
    "password_confirm": "SecurePass123!",
    "role": "USER"
  }'
```

### 2. Login
```bash
curl -X POST http://localhost:8000/api/auth/login/ \
  -H "Content-Type: application/json" \
  -d '{
    "email": "john@example.com",
    "password": "SecurePass123!"
  }'
```

### 3. Create a task
```bash
curl -X POST http://localhost:8000/api/tasks/ \
  -H "Authorization: Bearer YOUR_ACCESS_TOKEN" \
  -H "Content-Type: application/json" \
  -d '{
    "title": "Complete documentation",
    "description": "Write comprehensive API docs",
    "completed": false
  }'
```

### 4. List tasks with filters
```bash
# All tasks
curl -H "Authorization: Bearer TOKEN" \
  http://localhost:8000/api/tasks/

# Completed tasks only
curl -H "Authorization: Bearer TOKEN" \
  "http://localhost:8000/api/tasks/?completed=true"

# Search for "meeting"
curl -H "Authorization: Bearer TOKEN" \
  "http://localhost:8000/api/tasks/?search=meeting"
```

## 🧪 Running Tests
```bash
# Run all tests
python manage.py test

# Run specific test file
python manage.py test tests.test_tasks

# Run with verbosity
python manage.py test --verbosity=2

# Run with coverage (install coverage first)
pip install coverage
coverage run --source='.' manage.py test
coverage report
coverage html
```

## 🔐 Authentication

All endpoints except registration and login require JWT authentication.

### Required Headers
```
Authorization: Bearer <access_token>
Content-Type: application/json
```

### Token Lifetimes
- **Access Token**: 1 hour
- **Refresh Token**: 1 day

### Refresh Token Example
```bash
curl -X POST http://localhost:8000/api/auth/refresh/ \
  -H "Content-Type: application/json" \
  -d '{"refresh": "YOUR_REFRESH_TOKEN"}'
```

## 👥 Role-Based Permissions

### Regular User (USER role)
- Can create tasks
- Can view only their own tasks
- Can update only their own tasks
- Can delete only their own tasks

### Admin (ADMIN role)
- Can view ALL tasks (from all users)
- Can update ANY task
- Can delete ANY task
- Can manage users

## 🌐 Swagger Documentation

Access interactive API documentation at:
- **Swagger UI**: http://localhost:8000/api/docs/
- **ReDoc**: http://localhost:8000/api/redoc/

Features:
- Try out API endpoints directly
- View request/response schemas
- Authentication support
- Organized by tags (Authentication, Users, Tasks)

## 🚀 Production Deployment

1. **Update `.env` file**:
```
SECRET_KEY=your-production-secret-key
DEBUG=False
ALLOWED_HOSTS=yourdomain.com,www.yourdomain.com
```

2. **Use PostgreSQL** (recommended):
```python
DATABASES = {
    'default': {
        'ENGINE': 'django.db.backends.postgresql',
        'NAME': 'taskmanager_db',
        'USER': 'your_db_user',
        'PASSWORD': 'your_db_password',
        'HOST': 'localhost',
        'PORT': '5432',
    }
}
```

3. **Collect static files**:
```bash
python manage.py collectstatic
```

4. **Run with Gunicorn**:
```bash
gunicorn task_manager.wsgi:application --bind 0.0.0.0:8000
```

5. **Set up Nginx** as reverse proxy

6. **Enable HTTPS** with Let's Encrypt

## 📊 Database Schema

### User Model
- id (auto)
- email (unique)
- username
- first_name
- last_name
- password (hashed)
- role (ADMIN/USER)
- created_at
- updated_at

### Task Model
- id (auto)
- title
- description
- completed
- created_at
- updated_at
- created_by (FK to User)

## 📄 License

MIT License

## 👨‍💻 Developer

For questions or support, please open an issue on GitHub.