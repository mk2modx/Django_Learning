# 📘 Week 7: Deployment & Capstone Project

## 🎯 Learning Objectives
By the end of this week, you will:
- Prepare your Django project for production deployment
- Understand security settings and environment variables
- Deploy to a production server (PythonAnywhere / Railway / Render)
- Set up a production database (PostgreSQL)
- Build a complete capstone project integrating everything from Weeks 1–6

---

## 📅 Day 1: Production Security Settings

### Environment Variables

Never hardcode secrets. Use environment variables.

```bash
pip install python-decouple
pip freeze > requirements.txt
```

**Create `.env` file in project root (NEVER commit this):**
```env
SECRET_KEY=your-actual-secret-key-here
DEBUG=False
ALLOWED_HOSTS=localhost,127.0.0.1,yourdomain.com
DATABASE_URL=sqlite:///db.sqlite3
```

**Update `myproject/settings.py`:**
```python
from decouple import config, Csv

# Security
SECRET_KEY = config('SECRET_KEY')
DEBUG = config('DEBUG', default=False, cast=bool)
ALLOWED_HOSTS = config('ALLOWED_HOSTS', default='localhost', cast=Csv())
```

### Security Checklist

```python
# myproject/settings.py — Production settings

# HTTPS Settings
SECURE_SSL_REDIRECT = not DEBUG
SECURE_HSTS_SECONDS = 31536000  # 1 year
SECURE_HSTS_INCLUDE_SUBDOMAINS = True
SECURE_HSTS_PRELOAD = True

# Cookie Security
SESSION_COOKIE_SECURE = not DEBUG
CSRF_COOKIE_SECURE = not DEBUG
SESSION_COOKIE_HTTPONLY = True
CSRF_COOKIE_HTTPONLY = True

# Content Security
SECURE_CONTENT_TYPE_NOSNIFF = True
SECURE_BROWSER_XSS_FILTER = True
X_FRAME_OPTIONS = 'DENY'

# Session timeout (30 minutes)
SESSION_COOKIE_AGE = 1800
```

### Run Django's Security Check

```bash
python manage.py check --deploy
```

This will warn you about any missing security settings.

---

## 📅 Day 2: Database Setup (PostgreSQL)

### Why PostgreSQL?
- SQLite is great for development, but not production
- PostgreSQL handles concurrent users, is more robust, and supports advanced features

### Local PostgreSQL Setup

```bash
# Install PostgreSQL adapter
pip install psycopg2-binary
pip freeze > requirements.txt
```

**Update `.env`:**
```env
DATABASE_URL=postgres://username:password@localhost:5432/mydjangoapp
```

**Update `myproject/settings.py`:**
```python
import dj_database_url
from decouple import config

DATABASES = {
    'default': dj_database_url.config(
        default=config('DATABASE_URL', default='sqlite:///db.sqlite3')
    )
}
```

```bash
pip install dj-database-url
pip freeze > requirements.txt
```

### Or Keep it Simple (Split Settings)

```python
# myproject/settings.py

if DEBUG:
    DATABASES = {
        'default': {
            'ENGINE': 'django.db.backends.sqlite3',
            'NAME': BASE_DIR / 'db.sqlite3',
        }
    }
else:
    DATABASES = {
        'default': {
            'ENGINE': 'django.db.backends.postgresql',
            'NAME': config('DB_NAME'),
            'USER': config('DB_USER'),
            'PASSWORD': config('DB_PASSWORD'),
            'HOST': config('DB_HOST', default='localhost'),
            'PORT': config('DB_PORT', default='5432'),
        }
    }
```

### Migrate to New Database

```bash
python manage.py migrate
python manage.py createsuperuser
```

---

## 📅 Day 3: Static Files & Media for Production

### Static Files with WhiteNoise

WhiteNoise serves static files efficiently without needing Nginx.

```bash
pip install whitenoise
pip freeze > requirements.txt
```

**`myproject/settings.py`:**
```python
MIDDLEWARE = [
    'django.middleware.security.SecurityMiddleware',
    'whitenoise.middleware.WhiteNoiseMiddleware',  # Add after SecurityMiddleware
    # ... rest of middleware
]

# Static files
STATIC_URL = '/static/'
STATIC_ROOT = BASE_DIR / 'staticfiles'
STORAGES = {
    "staticfiles": {
        "BACKEND": "whitenoise.storage.CompressedManifestStaticFilesStorage",
    },
}
```

```bash
python manage.py collectstatic --noinput
```

### Media Files in Production

For user-uploaded files, use cloud storage in production:

```bash
pip install django-storages boto3  # For AWS S3
pip freeze > requirements.txt
```

```python
# myproject/settings.py — For AWS S3

if not DEBUG:
    STORAGES = {
        "default": {
            "BACKEND": "storages.backends.s3boto3.S3Boto3Storage",
        },
        "staticfiles": {
            "BACKEND": "whitenoise.storage.CompressedManifestStaticFilesStorage",
        },
    }
    AWS_ACCESS_KEY_ID = config('AWS_ACCESS_KEY_ID')
    AWS_SECRET_ACCESS_KEY = config('AWS_SECRET_ACCESS_KEY')
    AWS_STORAGE_BUCKET_NAME = config('AWS_STORAGE_BUCKET_NAME')
    AWS_S3_REGION_NAME = config('AWS_S3_REGION_NAME', default='us-east-1')
```

---

## 📅 Day 4: Deployment to Render (Free Tier)

### Step 1: Prepare Your Project

**Create `build.sh` in project root:**
```bash
#!/usr/bin/env bash
set -o errexit

pip install -r requirements.txt
python manage.py collectstatic --noinput
python manage.py migrate
```

**Create `Procfile` (if using Gunicorn):**
```
web: gunicorn myproject.wsgi:application
```

```bash
pip install gunicorn
pip freeze > requirements.txt
```

### Step 2: Create `render.yaml`

```yaml
databases:
  - name: mydjangoapp-db
    plan: free
    databaseName: mydjangoapp
    user: django

services:
  - type: web
    name: mydjangoapp
    plan: free
    runtime: python
    buildCommand: "./build.sh"
    startCommand: "gunicorn myproject.wsgi:application"
    envVars:
      - key: DATABASE_URL
        fromDatabase:
          name: mydjangoapp-db
          property: connectionString
      - key: SECRET_KEY
        generateValue: true
      - key: DEBUG
        value: "False"
      - key: ALLOWED_HOSTS
        value: ".onrender.com"
      - key: PYTHON_VERSION
        value: "3.12.0"
```

### Step 3: Git Setup

```bash
# Initialize git (if not already done)
git init

# Create .gitignore
cat > .gitignore << 'EOF'
# Python
__pycache__/
*.py[cod]
*.pyo
*.egg-info/
dist/
build/
*.egg

# Virtual Environment
venv/
env/
.venv/

# Django
db.sqlite3
db.sqlite3-journal
staticfiles/
media/

# Environment
.env
*.env

# IDE
.vscode/
.idea/
*.swp
*.swo
*~

# OS
.DS_Store
Thumbs.db
EOF

# First commit
git add .
git commit -m "Initial commit: Django blog project"
```

### Step 4: Deploy

1. Push to GitHub
2. Connect your GitHub repo to Render
3. Render auto-deploys on push

---

## 📅 Day 5: Alternative Deployment — PythonAnywhere (Free)

### Step-by-Step

1. **Sign up** at [pythonanywhere.com](https://www.pythonanywhere.com)

2. **Upload your code** (via Git or zip):
```bash
# On PythonAnywhere bash console
git clone https://github.com/yourusername/your-django-project.git
cd your-django-project
```

3. **Create virtual environment:**
```bash
mkvirtualenv --python=/usr/bin/python3.12 myenv
pip install -r requirements.txt
```

4. **Configure Web App:**
   - Go to Web tab → Add a new web app
   - Choose Manual Configuration → Python 3.12
   - Set source code path: `/home/yourusername/your-django-project`
   - Set virtualenv path: `/home/yourusername/.virtualenvs/myenv`

5. **Edit WSGI file** (linked on the Web tab):
```python
import os
import sys

path = '/home/yourusername/your-django-project'
if path not in sys.path:
    sys.path.append(path)

os.environ['DJANGO_SETTINGS_MODULE'] = 'myproject.settings'

from django.core.wsgi import get_wsgi_application
application = get_wsgi_application()
```

6. **Set up static files** on the Web tab:
   - URL: `/static/` → Directory: `/home/yourusername/your-django-project/staticfiles`
   - URL: `/media/` → Directory: `/home/yourusername/your-django-project/media`

7. **Run migrations and collect static:**
```bash
python manage.py migrate
python manage.py collectstatic
python manage.py createsuperuser
```

8. **Reload** the web app.

---

## 📅 Day 6–7: Capstone Project — Full-Featured Blog

Build a complete blog pulling together all 7 weeks. Here's the full architecture:

### Project Structure

```
Django_Test/
├── myproject/
│   ├── settings.py          # Week 7: Production settings
│   ├── urls.py               # Week 1 & 5: URL routing
│   └── wsgi.py               # Week 7: WSGI config
├── core/
│   ├── models.py             # Week 2: Post, Category, Tag, Comment
│   ├── views.py              # Week 5: CBVs for all pages
│   ├── forms.py              # Week 4: Post, Comment, Contact forms
│   ├── admin.py              # Week 2: Admin customization
│   ├── urls.py               # Week 1: App URL patterns
│   ├── api_views.py          # Week 5: REST API
│   ├── api_urls.py           # Week 5: API URLs
│   ├── serializers.py        # Week 5: DRF serializers
│   ├── mixins.py             # Week 5: Custom mixins
│   ├── tests.py              # Week 6: Comprehensive tests
│   ├── templates/core/       # Week 1 & 6: Templates + Bootstrap
│   │   ├── base.html
│   │   ├── home.html
│   │   ├── post_list.html
│   │   ├── post_detail.html
│   │   ├── post_form.html
│   │   ├── post_confirm_delete.html
│   │   ├── category_list.html
│   │   ├── search_results.html
│   │   └── about.html
│   └── static/core/          # Week 6: CSS, JS, Images
│       ├── css/style.css
│       ├── js/main.js
│       └── images/
├── accounts/                  # Week 4: User authentication
│   ├── views.py
│   ├── forms.py
│   ├── urls.py
│   └── templates/accounts/
│       ├── login.html
│       ├── register.html
│       └── profile.html
├── .env                       # Week 7: Environment variables
├── .gitignore                 # Week 7: Git ignore rules
├── requirements.txt           # Week 7: Dependencies
├── build.sh                   # Week 7: Deployment build script
└── manage.py                  # Week 1: CLI entry point
```

### Capstone Feature Checklist

Here's what your finished blog should include:

| Feature | Week Learned | Implementation |
|---------|-------------|----------------|
| Home page with recent posts | Week 1 | `HomeView` with `TemplateView` |
| Post list with pagination | Week 3 & 5 | `PostListView(ListView)` |
| Post detail with comments | Week 3 | `PostDetailView(DetailView)` |
| Create/Edit/Delete posts | Week 4 & 5 | `CreateView`, `UpdateView`, `DeleteView` |
| Categories & Tags | Week 2 | `Category`, `Tag` models + views |
| Search functionality | Week 3 | `Q` objects with search form |
| User registration | Week 4 | Custom registration form |
| User login/logout | Week 4 | Django auth views |
| User profiles | Week 4 | `Profile` model with signals |
| Comment system | Week 3 & 4 | `CommentForm` + `PostDetailView` |
| REST API | Week 5 | DRF ViewSets + Router |
| Bootstrap styling | Week 6 | Responsive templates |
| Custom CSS | Week 6 | `style.css` with post cards |
| Optimized queries | Week 6 | `select_related` + `prefetch_related` |
| Unit tests | Week 6 | Models, views, forms covered |
| Production settings | Week 7 | Environment variables, security |
| Deployment-ready | Week 7 | Gunicorn, WhiteNoise, PostgreSQL |

### Final `requirements.txt`

```
Django>=5.0,<6.1
djangorestframework>=3.15
django-debug-toolbar>=4.0
python-decouple>=3.8
dj-database-url>=2.0
psycopg2-binary>=2.9
whitenoise>=6.5
gunicorn>=21.2
coverage>=7.0
Pillow>=10.0
```

---

## ✅ Week 7 & Capstone Checklist

### Deployment
- [ ] Moved `SECRET_KEY` to environment variable
- [ ] Set `DEBUG = False` for production
- [ ] Configured `ALLOWED_HOSTS`
- [ ] Set up security settings (HTTPS, cookies, headers)
- [ ] Ran `python manage.py check --deploy` with no warnings
- [ ] Configured PostgreSQL (or understand how to)
- [ ] Set up WhiteNoise for static files
- [ ] Created `.gitignore` with proper exclusions
- [ ] Created `requirements.txt` with all dependencies
- [ ] Deployed to at least one platform (Render/PythonAnywhere)

### Capstone
- [ ] Blog has full CRUD for posts
- [ ] Categories and tags are working
- [ ] Search returns relevant results
- [ ] User auth (register, login, logout, profile)
- [ ] Comment system on posts
- [ ] REST API returns JSON data
- [ ] All pages use Bootstrap with custom CSS
- [ ] At least 10 passing tests
- [ ] No N+1 query problems
- [ ] README.md documents how to run the project

---

## 🏆 Week 7 Challenges

1. **Custom Domain**: Set up a custom domain for your deployed blog
2. **Email Notifications**: Send email when someone comments on your post
3. **Social Auth**: Add "Login with Google/GitHub" using `django-allauth`
4. **CI/CD Pipeline**: Set up GitHub Actions to run tests on every push
5. **Dockerize**: Create a `Dockerfile` and `docker-compose.yml` for your project

### Bonus: GitHub Actions CI

**`.github/workflows/django.yml`:**
```yaml
name: Django CI

on:
  push:
    branches: [ main ]
  pull_request:
    branches: [ main ]

jobs:
  test:
    runs-on: ubuntu-latest

    steps:
    - uses: actions/checkout@v4

    - name: Set up Python
      uses: actions/setup-python@v5
      with:
        python-version: '3.12'

    - name: Install dependencies
      run: |
        python -m pip install --upgrade pip
        pip install -r requirements.txt

    - name: Run tests
      env:
        SECRET_KEY: test-secret-key-for-ci
        DEBUG: "True"
      run: |
        python manage.py test
        coverage run manage.py test
        coverage report --fail-under=80
```

---

## 🎉 Congratulations!

You've completed the full 7-week Django learning path! Here's what you've mastered:

| Week | Topic | Skills Gained |
|------|-------|--------------|
| 1 | Views, URLs, Templates | FBVs, URL routing, DTL, template inheritance |
| 2 | Models, Database, Admin | Django ORM, migrations, admin customization |
| 3 | Dynamic Content | Detail views, pagination, search, filters |
| 4 | Forms & Authentication | Forms, ModelForms, user auth, file uploads |
| 5 | CBVs & REST APIs | Generic views, mixins, DRF, serializers |
| 6 | Testing & Performance | Unit tests, static files, caching, optimization |
| 7 | Deployment & Capstone | Security, PostgreSQL, deployment, CI/CD |

### What's Next?
- **Django Channels** — Real-time WebSocket support
- **Celery** — Background task processing
- **GraphQL** — Alternative to REST with `graphene-django`
- **Microservices** — Split your app into services
- **Frontend Frameworks** — React/Vue/HTMX with your Django API
- **Advanced Security** — OAuth2, JWT tokens, rate limiting

---

## 📚 Resources

- [Django Deployment Checklist](https://docs.djangoproject.com/en/stable/howto/deployment/checklist/)
- [Render Django Deployment Guide](https://docs.render.com/deploy-django)
- [PythonAnywhere Django Tutorial](https://help.pythonanywhere.com/pages/DeployExistingDjangoProject/)
- [WhiteNoise Documentation](https://whitenoise.readthedocs.io/)
- [Django Security Guide](https://docs.djangoproject.com/en/stable/topics/security/)
- [GitHub Actions for Django](https://docs.github.com/en/actions/automating-builds-and-tests/building-and-testing-python)
