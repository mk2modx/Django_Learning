# Dockerizing Django: A Complete Guide for Full Stack Developers

## 📚 Table of Contents

1. [Introduction to Docker](#introduction-to-docker)
2. [Why Docker for Django?](#why-docker-for-django)
3. [Docker Fundamentals](#docker-fundamentals)
4. [Project Structure](#project-structure)
5. [Lab Environment Setup](#lab-environment-setup)
6. [Production Environment Setup](#production-environment-setup)
7. [Django + PostgreSQL + Nginx Architecture](#django--postgresql--nginx-architecture)
8. [Step-by-Step Implementation](#step-by-step-implementation)
9. [Testing and Debugging](#testing-and-debugging)
10. [Best Practices](#best-practices)
11. [Troubleshooting Guide](#troubleshooting-guide)
12. [Learning Resources](#learning-resources)

---

## 🎯 Introduction to Docker

### What is Docker?

**Docker** is a platform for developing, shipping, and running applications in containers. A container is a standard unit of software that packages up code and all its dependencies so the application runs quickly and reliably from one computing environment to another.

### Key Concepts

- **Image**: A read-only template with instructions for creating a container
- **Container**: A runnable instance of an image
- **Dockerfile**: A text document with all commands to build an image
- **Docker Compose**: Tool for defining and running multi-container applications
- **Volume**: Persistent data storage outside the container's lifecycle
- **Network**: Communication between containers

### Benefits of Docker

✅ **Consistency**: Same environment everywhere (development, testing, production)  
✅ **Isolation**: No conflicts between projects or system packages  
✅ **Portability**: Run anywhere Docker is installed  
✅ **Scalability**: Easy to scale applications horizontally  
✅ **Efficiency**: Lightweight compared to virtual machines  
✅ **Version Control**: Version your environment like your code  

---

## 🐘 Why Docker for Django?

### Traditional Django Deployment Challenges

❌ **Dependency Hell**: Different Python versions, conflicting packages  
❌ **Environment Mismatch**: "Works on my machine" syndrome  
❌ **Database Setup**: PostgreSQL/MySQL installation and configuration  
❌ **Web Server Config**: Nginx/Apache setup complexities  
❌ **Environment Variables**: Managing secrets across environments  

### Docker Solution

✅ **Complete Isolation**: Each project has its own environment  
✅ **Reproducible Builds**: Same container everywhere  
✅ **Easy Database Setup**: PostgreSQL in a container, ready in seconds  
✅ **Nginx Integration**: Reverse proxy configured and running  
✅ **Environment Management**: `.env` files and Docker secrets  

---

## 📖 Docker Fundamentals

### Essential Docker Commands

```bash
# Images
docker images                    # List all images
docker build -t name:tag .       # Build an image
docker rmi image_name           # Remove an image

# Containers
docker ps                       # List running containers
docker ps -a                    # List all containers
docker run -it image_name       # Run a container
docker stop container_id        # Stop a container
docker rm container_id          # Remove a container
docker logs container_id        # View container logs
docker exec -it container_id bash  # Enter container

# Docker Compose
docker-compose up -d            # Start services in background
docker-compose down             # Stop and remove containers
docker-compose logs -f          # Follow logs
docker-compose restart          # Restart services
docker-compose build --no-cache # Rebuild without cache

# Volumes
docker volume ls                # List volumes
docker volume rm volume_name    # Remove volume

# Networks
docker network ls               # List networks
docker network inspect network  # Inspect network details
```

### Dockerfile Instructions Reference

```dockerfile
# Base image
FROM python:3.11-slim

# Set working directory
WORKDIR /app

# Set environment variables
ENV PYTHONDONTWRITEBYTECODE=1
ENV PYTHONUNBUFFERED=1

# Install system dependencies
RUN apt-get update && apt-get install -y \
    gcc \
    postgresql-client \
    && rm -rf /var/lib/apt/lists/*

# Copy requirements first (better caching)
COPY requirements.txt .

# Install Python dependencies
RUN pip install --no-cache-dir -r requirements.txt

# Copy project code
COPY . .

# Expose port
EXPOSE 8000

# Run application
CMD ["gunicorn", "myproject.wsgi:application", "--bind", "0.0.0.0:8000"]
```

---

## 🏗️ Project Structure

### Complete Dockerized Django Project

```
Django_Learning/
├── docker/
│   ├── lab/
│   │   ├── Dockerfile                    # Lab environment Dockerfile
│   │   ├── docker-compose.yml           # Lab compose file
│   │   └── .env.lab                     # Lab environment variables
│   ├── production/
│   │   ├── Dockerfile                    # Production Dockerfile
│   │   ├── docker-compose.yml           # Production compose file
│   │   ├── nginx/
│   │   │   ├── Dockerfile               # Custom Nginx Dockerfile
│   │   │   └── nginx.conf               # Nginx configuration
│   │   └── .env.prod                    # Production environment variables
├── myproject/
│   ├── settings.py
│   ├── settings_lab.py                  # Lab-specific settings
│   ├── settings_prod.py                 # Production-specific settings
│   ├── wsgi.py
│   └── asgi.py
├── core/
│   └── ...
├── .dockerignore                        # Docker ignore file
├── requirements.txt
├── requirements-lab.txt                 # Lab requirements
├── requirements-prod.txt               # Production requirements
└── manage.py
```

---

## 🧪 Lab Environment Setup

### Purpose

The lab environment is designed for **learning and development**:
- Hot reloading enabled
- Debug mode on
- SQLite database (simple, no setup)
- Development server (runserver)
- Detailed error pages
- Interactive Python shell access

### 1. Lab Dockerfile

**File**: `docker/lab/Dockerfile`

```dockerfile
# Use official Python slim image
FROM python:3.11-slim

# Environment settings for development
ENV PYTHONDONTWRITEBYTECODE=1
ENV PYTHONUNBUFFERED=1
ENV DJANGO_SETTINGS_MODULE=myproject.settings_lab
ENV DEBUG=1

# Set working directory
WORKDIR /app

# Install system dependencies
RUN apt-get update && apt-get install -y \
    # Build tools
    gcc \
    python3-dev \
    # PostgreSQL client (for future use)
    postgresql-client \
    # Git (for installing packages)
    git \
    # Utilities
    curl \
    wget \
    # Cleanup
    && rm -rf /var/lib/apt/lists/*

# Create non-root user for security
RUN useradd -m -u 1000 djangouser

# Copy requirements first for better caching
COPY requirements-lab.txt .

# Install Python dependencies
RUN pip install --no-cache-dir -r requirements-lab.txt

# Copy project code
COPY . .

# Change ownership to non-root user
RUN chown -R djangouser:djangouser /app

# Switch to non-root user
USER djangouser

# Expose Django development server port
EXPOSE 8000

# Health check
HEALTHCHECK --interval=30s --timeout=10s --start-period=5s --retries=3 \
    CMD python manage.py check --deploy || exit 1

# Run Django development server with auto-reload
# Note: For hot reloading in Docker, we use a different approach
CMD ["sh", "-c", "python manage.py runserver 0.0.0.0:8000"]
```

### 2. Lab Docker Compose

**File**: `docker/lab/docker-compose.yml`

```yaml
version: '3.8'

services:
  # Django Development Server
  web:
    build:
      context: ../../
      dockerfile: docker/lab/Dockerfile
    container_name: django-lab-web
    ports:
      - "8000:8000"
    volumes:
      # Mount code for hot reloading
      - ../../:/app
      # Persist static files
      - static_volume:/app/static
      # Persist media files
      - media_volume:/app/media
    environment:
      - DEBUG=1
      - DJANGO_SETTINGS_MODULE=myproject.settings_lab
      - PYTHONUNBUFFERED=1
    command: >
      sh -c "python manage.py migrate && 
             python manage.py runserver 0.0.0.0:8000"
    networks:
      - django-lab-network

  # Django Shell Service (for learning)
  shell:
    build:
      context: ../../
      dockerfile: docker/lab/Dockerfile
    container_name: django-lab-shell
    volumes:
      - ../../:/app
      - static_volume:/app/static
      - media_volume:/app/media
    environment:
      - DEBUG=1
      - DJANGO_SETTINGS_MODULE=myproject.settings_lab
    command: python manage.py shell
    networks:
      - django-lab-network
    profiles:
      - shell

  # Django Tests Service
  tests:
    build:
      context: ../../
      dockerfile: docker/lab/Dockerfile
    container_name: django-lab-tests
    volumes:
      - ../../:/app
    environment:
      - DEBUG=0
      - DJANGO_SETTINGS_MODULE=myproject.settings_lab
    command: python manage.py test
    networks:
      - django-lab-network
    profiles:
      - test

volumes:
  static_volume:
  media_volume:

networks:
  django-lab-network:
    driver: bridge
```

### 3. Lab Settings

**File**: `myproject/settings_lab.py`

```python
from .settings import *

# Override settings for lab environment

# SECURITY WARNING: Keep this True for development!
DEBUG = True

ALLOWED_HOSTS = ['localhost', '127.0.0.1', 'django-lab-web', 'web']

# Use SQLite for simplicity in lab
DATABASES = {
    'default': {
        'ENGINE': 'django.db.backends.sqlite3',
        'NAME': BASE_DIR / 'db_lab.sqlite3',
    }
}

# Static files (CSS, JavaScript, Images)
STATIC_URL = '/static/'
STATICFILES_DIRS = [BASE_DIR / "static"]
STATIC_ROOT = BASE_DIR / "staticfiles"

# Media files (user uploads)
MEDIA_URL = '/media/'
MEDIA_ROOT = BASE_DIR / "media"

# Email backend for development (prints to console)
EMAIL_BACKEND = 'django.core.mail.backends.console.EmailBackend'

# Logging for debugging
LOGGING = {
    'version': 1,
    'disable_existing_loggers': False,
    'formatters': {
        'verbose': {
            'format': '{levelname} {asctime} {module} {message}',
            'style': '{',
        },
    },
    'handlers': {
        'console': {
            'class': 'logging.StreamHandler',
            'formatter': 'verbose',
        },
    },
    'root_logger': {
        'handlers': ['console'],
        'level': 'DEBUG',
    },
}

# Enable Django debug toolbar for learning
INSTALLED_APPS += ['debug_toolbar']

MIDDLEWARE += [
    'debug_toolbar.middleware.DebugToolbarMiddleware',
]

INTERNAL_IPS = [
    "127.0.0.1",
]
```

### 4. Lab Requirements

**File**: `requirements-lab.txt`

```txt
# Core Django
Django>=5.0,<6.0

# Development tools
django-debug-toolbar>=3.2
ipython>=8.0
django-extensions>=3.2

# For future PostgreSQL support
psycopg2-binary>=2.9

# Testing
pytest>=7.0
pytest-django>=4.0
factory-boy>=3.0

# Code quality
black>=23.0
flake8>=6.0
isort>=5.0
```

### 5. Lab Environment Variables

**File**: `docker/lab/.env.lab`

```bash
# Django Settings
DEBUG=1
DJANGO_SETTINGS_MODULE=myproject.settings_lab
SECRET_KEY=django-insecure-lab-secret-key-change-in-production

# Database (SQLite for lab)
DB_ENGINE=django.db.backends.sqlite3
DB_NAME=db_lab.sqlite3

# Environment
ENVIRONMENT=lab
PYTHONUNBUFFERED=1
PYTHONDONTWRITEBYTECODE=1

# Ports
DJANGO_PORT=8000
```

---

## 🚀 Production Environment Setup

### Purpose

The production environment is optimized for **live deployments**:
- Debug mode off
- PostgreSQL database
- Gunicorn ASGI/WSGI server
- Nginx reverse proxy
- Static file serving
- Security hardening
- Performance optimization

### Architecture Overview

```
Internet
    ↓
[Load Balancer - Optional]
    ↓
[Nginx: Port 80/443]
    ↓ (port 8000)
[Gunicorn + Django]
    ↓
[PostgreSQL]
```

### 1. Production Dockerfile

**File**: `docker/production/Dockerfile`

```dockerfile
# Multi-stage build for optimization
# ======================================

# Stage 1: Builder
FROM python:3.11-slim as builder

# Set environment variables
ENV PYTHONDONTWRITEBYTECODE=1
ENV PYTHONUNBUFFERED=1

# Install build dependencies
RUN apt-get update && apt-get install -y \
    gcc \
    libpq-dev \
    && rm -rf /var/lib/apt/lists/*

# Create virtual environment
RUN python -m venv /opt/venv
ENV PATH="/opt/venv/bin:$PATH"

# Copy requirements
WORKDIR /app
COPY requirements-prod.txt .

# Install Python dependencies into virtual environment
RUN pip install --no-cache-dir -r requirements-prod.txt

# Stage 2: Runtime
FROM python:3.11-slim as runtime

# Set environment variables
ENV PYTHONDONTWRITEBYTECODE=1
ENV PYTHONUNBUFFERED=1
ENV PATH="/opt/venv/bin:$PATH"

# Install runtime dependencies only
RUN apt-get update && apt-get install -y \
    # PostgreSQL client
    libpq5 \
    # curl for health checks
    curl \
    # Cleanup
    && rm -rf /var/lib/apt/lists/* \
    && apt-get autoremove -y \
    && apt-get clean

# Create non-root user for security
RUN groupadd --gid 1000 djangogroup \
    && useradd --uid 1000 --gid djangogroup --shell /bin/bash --create-home djangouser

# Copy virtual environment from builder
COPY --from=builder /opt/venv /opt/venv

# Set working directory
WORKDIR /app

# Copy project code
COPY --chown=djangouser:djangogroup . .

# Create directories for static and media files
RUN mkdir -p /app/static /app/media /app/logs \
    && chown -R djangouser:djangouser /app

# Switch to non-root user
USER djangouser

# Expose port
EXPOSE 8000

# Health check
HEALTHCHECK --interval=30s --timeout=10s --start-period=5s --retries=3 \
    CMD curl -f http://localhost:8000/health/ || exit 1

# Run with Gunicorn
CMD ["gunicorn", "--config", "gunicorn.conf.py", "myproject.wsgi:application"]
```

### 2. Production Docker Compose

**File**: `docker/production/docker-compose.yml`

```yaml
version: '3.8'

services:
  # Django Application
  web:
    build:
      context: ../../
      dockerfile: docker/production/Dockerfile
      target: runtime
    container_name: django-prod-web
    restart: unless-stopped
    env_file:
      - .env.prod
    environment:
      - DJANGO_SETTINGS_MODULE=myproject.settings_prod
      - PYTHONUNBUFFERED=1
    volumes:
      - static_volume:/app/static
      - media_volume:/app/media
      - logs_volume:/app/logs
    ports:
      - "8000:8000"  # For debugging only, not exposed in production
    networks:
      - django-prod-network
    depends_on:
      db:
        condition: service_healthy
    healthcheck:
      test: ["CMD", "curl", "-f", "http://localhost:8000/health/"]
      interval: 30s
      timeout: 10s
      retries: 3
      start_period: 40s

  # Nginx Reverse Proxy
  nginx:
    build:
      context: ./nginx
      dockerfile: Dockerfile
    container_name: django-prod-nginx
    restart: unless-stopped
    ports:
      - "80:80"
      - "443:443"  # For SSL (if configured)
    volumes:
      - static_volume:/app/static:ro
      - media_volume:/app/media:ro
      - ./nginx/nginx.conf:/etc/nginx/nginx.conf:ro
      - nginx_logs:/var/log/nginx
    networks:
      - django-prod-network
    depends_on:
      - web
    healthcheck:
      test: ["CMD", "nginx", "-t"]
      interval: 30s
      timeout: 10s
      retries: 3

  # PostgreSQL Database
  db:
    image: postgres:15-alpine
    container_name: django-prod-db
    restart: unless-stopped
    env_file:
      - .env.prod
    environment:
      - POSTGRES_INITDB_ARGS=-E=UTF8
    volumes:
      - postgres_data:/var/lib/postgresql/data
      - ./scripts/init-db.sql:/docker-entrypoint-initdb.d/init-db.sql:ro
    ports:
      - "5432:5432"  # For debugging only
    networks:
      - django-prod-network
    healthcheck:
      test: ["CMD-SHELL", "pg_isready -U ${POSTGRES_USER}"]
      interval: 10s
      timeout: 5s
      retries: 5
      start_period: 10s

  # Redis for caching (optional but recommended)
  redis:
    image: redis:7-alpine
    container_name: django-prod-redis
    restart: unless-stopped
    command: redis-server --appendonly yes
    volumes:
      - redis_data:/data
    ports:
      - "6379:6379"  # For debugging only
    networks:
      - django-prod-network
    healthcheck:
      test: ["CMD", "redis-cli", "ping"]
      interval: 10s
      timeout: 5s
      retries: 5

volumes:
  postgres_data:
    driver: local
  static_volume:
    driver: local
  media_volume:
    driver: local
  redis_data:
    driver: local
  logs_volume:
    driver: local

networks:
  django-prod-network:
    driver: bridge
```

### 3. Production Settings

**File**: `myproject/settings_prod.py`

```python
import os
from pathlib import Path
from .settings import *

# SECURITY SETTINGS
DEBUG = False
ALLOWED_HOSTS = [
    'yourdomain.com',
    'www.yourdomain.com',
    'localhost',
    '127.0.0.1',
]

SECRET_KEY = os.environ.get('SECRET_KEY')

# SECURITY SETTINGS
SECURE_SSL_REDIRECT = True
SESSION_COOKIE_SECURE = True
CSRF_COOKIE_SECURE = True
SECURE_BROWSER_XSS_FILTER = True
SECURE_CONTENT_TYPE_NOSNIFF = True
X_FRAME_OPTIONS = 'DENY'

# DATABASE
DATABASES = {
    'default': {
        'ENGINE': 'django.db.backends.postgresql',
        'NAME': os.environ.get('POSTGRES_DB'),
        'USER': os.environ.get('POSTGRES_USER'),
        'PASSWORD': os.environ.get('POSTGRES_PASSWORD'),
        'HOST': 'db',  # Docker service name
        'PORT': '5432',
        'CONN_MAX_AGE': 600,  # Persistent connections
        'OPTIONS': {
            'connect_timeout': 10,
        },
    }
}

# STATIC FILES
STATIC_URL = '/static/'
STATIC_ROOT = BASE_DIR / 'staticfiles'
STATICFILES_STORAGE = 'django.contrib.staticfiles.storage.ManifestStaticFilesStorage'

# MEDIA FILES
MEDIA_URL = '/media/'
MEDIA_ROOT = BASE_DIR / 'media'

# CACHING WITH REDIS
CACHES = {
    'default': {
        'BACKEND': 'django.core.cache.backends.redis.RedisCache',
        'LOCATION': 'redis://redis:6379/1',
        'KEY_PREFIX': 'django-prod',
        'OPTIONS': {
            'CLIENT_CLASS': 'django.core.cache.backends.redis.RedisClient',
        },
    }
}

# SESSION BACKEND
SESSION_ENGINE = 'django.contrib.sessions.backends.cache'
SESSION_CACHE_ALIAS = 'default'

# EMAIL CONFIGURATION
EMAIL_BACKEND = 'django.core.mail.backends.smtp.EmailBackend'
EMAIL_HOST = os.environ.get('EMAIL_HOST', 'smtp.gmail.com')
EMAIL_PORT = int(os.environ.get('EMAIL_PORT', 587))
EMAIL_USE_TLS = True
EMAIL_HOST_USER = os.environ.get('EMAIL_HOST_USER')
EMAIL_HOST_PASSWORD = os.environ.get('EMAIL_HOST_PASSWORD')
DEFAULT_FROM_EMAIL = os.environ.get('DEFAULT_FROM_EMAIL')

# LOGGING
LOGGING = {
    'version': 1,
    'disable_existing_loggers': False,
    'formatters': {
        'verbose': {
            'format': '{levelname} {asctime} {module} {process:d} {thread:d} {message}',
            'style': '{',
        },
    },
    'handlers': {
        'file': {
            'level': 'WARNING',
            'class': 'logging.handlers.RotatingFileHandler',
            'filename': '/app/logs/django.log',
            'maxBytes': 1024 * 1024 * 5,  # 5 MB
            'backupCount': 5,
            'formatter': 'verbose',
        },
        'console': {
            'class': 'logging.StreamHandler',
            'formatter': 'verbose',
        },
    },
    'loggers': {
        'django': {
            'handlers': ['file', 'console'],
            'level': 'WARNING',
            'propagate': True,
        },
    },
}

# SECURITY: Disable debug toolbar in production
INSTALLED_APPS = [app for app in INSTALLED_APPS if app != 'debug_toolbar']
MIDDLEWARE = [m for m in MIDDLEWARE if m != 'debug_toolbar.middleware.DebugToolbarMiddleware']
```

### 4. Nginx Configuration

**File**: `docker/production/nginx/nginx.conf`

```nginx
# Nginx configuration for Django with Gunicorn

user nginx;
worker_processes auto;
error_log /var/log/nginx/error.log warn;
pid /var/run/nginx.pid;

events {
    worker_connections 1024;
    use epoll;
    multi_accept on;
}

http {
    include /etc/nginx/mime.types;
    default_type application/octet-stream;

    # Logging format
    log_format main '$remote_addr - $remote_user [$time_local] "$request" '
                    '$status $body_bytes_sent "$http_referer" '
                    '"$http_user_agent" "$http_x_forwarded_for" '
                    'rt=$request_time uct="$upstream_connect_time" '
                    'uht="$upstream_header_time" urt="$upstream_response_time"';

    access_log /var/log/nginx/access.log main;

    # Optimizations
    sendfile on;
    tcp_nopush on;
    tcp_nodelay on;
    keepalive_timeout 65;
    types_hash_max_size 2048;
    client_max_body_size 10M;  # Maximum upload size

    # Gzip compression
    gzip on;
    gzip_vary on;
    gzip_proxied any;
    gzip_comp_level 6;
    gzip_types text/plain text/css text/xml application/json application/javascript application/rss+xml application/atom+xml image/svg+xml;

    # Upstream Gunicorn servers
    upstream django {
        server web:8000;
        keepalive 32;
    }

    # Main server block
    server {
        listen 80;
        server_name _;

        # Redirect HTTP to HTTPS (uncomment for production with SSL)
        # return 301 https://$server_name$request_uri;

        # Django application
        location / {
            proxy_pass http://django;
            proxy_set_header Host $host;
            proxy_set_header X-Real-IP $remote_addr;
            proxy_set_header X-Forwarded-For $proxy_add_x_forwarded_for;
            proxy_set_header X-Forwarded-Proto $scheme;
            proxy_http_version 1.1;
            proxy_set_header Connection "";
            proxy_connect_timeout 60s;
            proxy_send_timeout 60s;
            proxy_read_timeout 60s;
        }

        # Static files
        location /static/ {
            alias /app/static/;
            expires 30d;
            add_header Cache-Control "public, immutable";
            access_log off;
        }

        # Media files
        location /media/ {
            alias /app/media/;
            expires 7d;
            add_header Cache-Control "public";
        }

        # Health check endpoint
        location /nginx-health/ {
            access_log off;
            return 200 "Nginx is running\n";
            add_header Content-Type text/plain;
        }

        # Deny access to hidden files
        location ~ /\. {
            deny all;
            access_log off;
            log_not_found off;
        }

        # Error pages
        error_page 500 502 503 504 /500.html;
        location = /500.html {
            root /usr/share/nginx/html;
            internal;
        }
    }

    # SSL Server (uncomment and configure for production)
    # server {
    #     listen 443 ssl http2;
    #     server_name yourdomain.com www.yourdomain.com;

    #     ssl_certificate /etc/ssl/certs/yourdomain.crt;
    #     ssl_certificate_key /etc/ssl/private/yourdomain.key;
    #     ssl_protocols TLSv1.2 TLSv1.3;
    #     ssl_ciphers HIGH:!aNULL:!MD5;
    #     ssl_prefer_server_ciphers on;
    #     ssl_session_cache shared:SSL:10m;
    #     ssl_session_timeout 10m;

    #     # ... same locations as above ...
    # }
}
```

### 5. Nginx Dockerfile

**File**: `docker/production/nginx/Dockerfile`

```dockerfile
FROM nginx:1.25-alpine

# Remove default configuration
RUN rm /etc/nginx/conf.d/default.conf

# Copy custom configuration
COPY nginx.conf /etc/nginx/nginx.conf

# Set permissions
RUN chown -R nginx:nginx /var/log/nginx \
    && chown -R nginx:nginx /var/cache/nginx \
    && chown -R nginx:nginx /var/run

# Expose ports
EXPOSE 80 443

# Health check
HEALTHCHECK --interval=30s --timeout=10s --start-period=5s --retries=3 \
    CMD curl -f http://localhost/nginx-health/ || exit 1

# Start nginx
CMD ["nginx", "-g", "daemon off;"]
```

### 6. Production Environment Variables

**File**: `docker/production/.env.prod`

```bash
# Django
DEBUG=0
DJANGO_SETTINGS_MODULE=myproject.settings_prod
SECRET_KEY=your-super-secret-key-change-this-in-production

# Database
POSTGRES_USER=django_user
POSTGRES_PASSWORD=your-strong-password-change-this
POSTGRES_DB=django_db

# Email
EMAIL_HOST=smtp.gmail.com
EMAIL_PORT=587
EMAIL_HOST_USER=your-email@gmail.com
EMAIL_HOST_PASSWORD=your-app-password
DEFAULT_FROM_EMAIL=Django App <noreply@yourdomain.com>

# Environment
ENVIRONMENT=production
PYTHONUNBUFFERED=1
PYTHONDONTWRITEBYTECODE=1

# Gunicorn
GUNICORN_WORKERS=4
GUNICORN_THREADS=2
GUNICORN_TIMEOUT=120

# Redis
REDIS_URL=redis://redis:6379/0
```

### 7. Gunicorn Configuration

**File**: `gunicorn.conf.py`

```python
import multiprocessing
import os

# Bind
bind = "0.0.0.0:8000"

# Workers
workers = int(os.environ.get('GUNICORN_WORKERS', multiprocessing.cpu_count() * 2 + 1))
worker_class = "gthread"
threads = int(os.environ.get('GUNICORN_THREADS', 2))

# Timeout
timeout = int(os.environ.get('GUNICORN_TIMEOUT', 120))

# Logging
accesslog = "/app/logs/access.log"
errorlog = "/app/logs/error.log"
loglevel = "info"

# Process naming
proc_name = "django-prod"

# Server mechanics
keepalive = 5

# Security
enable_stdio_inheritance = False
```

### 8. Database Initialization Script

**File**: `docker/production/scripts/init-db.sql`

```sql
-- PostgreSQL initialization script

-- Create extension for UUID generation
CREATE EXTENSION IF NOT EXISTS "uuid-ossp";

-- Create user with password (if not exists)
-- Note: This is handled by POSTGRES_USER/PASSWORD env vars in Docker

-- Create database (if not exists)
-- Note: This is handled by POSTGRES_DB env var in Docker

-- Grant privileges
-- GRANT ALL PRIVILEGES ON DATABASE django_db TO django_user;

-- Create indexes for common queries (add as needed)
-- CREATE INDEX idx_created_at ON your_table(created_at);

-- Vacuum and analyze
VACUUM ANALYZE;
```

### 9. Production Requirements

**File**: `requirements-prod.txt`

```txt
# Core Django
Django>=5.0,<6.0

# WSGI Server
gunicorn>=21.0

# Database
psycopg2-binary>=2.9

# Caching
redis>=4.6
django-redis>=5.4

# Static files optimization
whitenoise>=6.6

# Security
python-security>=1.0

# Monitoring (optional)
sentry-sdk>=1.30
django-sentry-sdk>=3.0

# Email
django-anymail>=10.0

# Code quality (for CI/CD)
black>=23.0
flake8>=6.0
```

---

## 🏛️ Django + PostgreSQL + Nginx Architecture

### Component Roles

#### 1. **Nginx (Reverse Proxy)**
- **Port**: 80 (HTTP), 443 (HTTPS)
- **Responsibilities**:
  - Handle incoming HTTP/HTTPS requests
  - Serve static files efficiently
  - Load balancing (if multiple Django instances)
  - SSL/TLS termination
  - Compression (Gzip)
  - Rate limiting
  - Security headers

#### 2. **Gunicorn (WSGI Server)**
- **Port**: 8000 (internal)
- **Responsibilities**:
  - Run Django application
  - Manage worker processes
  - Handle concurrent requests
  - Process management

#### 3. **Django (Web Framework)**
- **Responsibilities**:
  - Business logic
  - ORM operations
  - Template rendering
  - Request/response handling

#### 4. **PostgreSQL (Database)**
- **Port**: 5432 (internal)
- **Responsibilities**:
  - Data storage
  - Query processing
  - Transactions
  - Indexes and optimization

#### 5. **Redis (Cache - Optional)**
- **Port**: 6379 (internal)
- **Responsibilities**:
  - Session storage
  - Caching
  - Task queues (Celery)

### Data Flow

```
User Request (HTTP/HTTPS)
        ↓
    Nginx
        ↓ (Reverse Proxy)
   Gunicorn
        ↓ (WSGI)
    Django
        ↓ (ORM)
  PostgreSQL
        ↓
   Response
```

### Network Architecture

```
┌─────────────────────────────────────────────────┐
│           Docker Network (Bridge)               │
│                                                 │
│  ┌──────────┐    ┌──────────┐    ┌──────────┐ │
│  │  Nginx   │────│ Gunicorn │────│ PostgreSQL│ │
│  │  :80     │    │  :8000   │    │  :5432   │ │
│  └──────────┘    └──────────┘    └──────────┘ │
│       │              │                        │
│       │              └──────────┐             │
│       │                         │             │
│       └──────────┐              │             │
│                  │              │             │
│         ┌────────▼──────────────▼────────┐   │
│         │         Docker Host            │   │
│         └────────────────────────────────┘   │
└─────────────────────────────────────────────────┘
         │
         │
    Internet
```

---

## 🛠️ Step-by-Step Implementation

### Phase 1: Lab Environment

#### Step 1: Create Directory Structure

```bash
cd Django_Learning
mkdir -p docker/lab
mkdir -p docker/production/nginx
mkdir -p docker/production/scripts
mkdir -p static media
```

#### Step 2: Create Lab Files

Create all the lab environment files as shown above.

#### Step 3: Create .dockerignore

**File**: `.dockerignore`

```dockerignore
# Python
__pycache__/
*.py[cod]
*$py.class
*.so
.Python
env/
venv/
.venv/
ENV/

# Django
*.log
db.sqlite3
db_lab.sqlite3
media/
staticfiles/

# IDE
.vscode/
.idea/
*.swp
*.swo
*~

# Git
.git/
.gitignore

# Docker
docker/

# Testing
.coverage
htmlcov/
.tox/
.pytest_cache/

# Documentation
*.md
!README.md

# Environment files
.env
.env.*
*.env

# OS
.DS_Store
Thumbs.db
```

#### Step 4: Build and Run Lab Environment

```bash
# Navigate to lab directory
cd docker/lab

# Build and start containers
docker-compose up -d --build

# View logs
docker-compose logs -f web

# Stop containers
docker-compose down

# Stop and remove volumes (clean slate)
docker-compose down -v
```

#### Step 5: Access Your Lab

- **Django Admin**: http://localhost:8000/admin/
- **Home Page**: http://localhost:8000/
- **Debug Toolbar**: http://localhost:8000/?debug=1

#### Step 6: Interactive Learning

```bash
# Enter Django shell
docker-compose run shell python manage.py shell

# Run tests
docker-compose --profile test run tests python manage.py test

# Enter web container
docker-compose exec web bash

# Run migrations
docker-compose exec web python manage.py migrate

# Create superuser
docker-compose exec web python manage.py createsuperuser
```

### Phase 2: Production Environment

#### Step 1: Create Production Files

Create all production environment files as shown above.

#### Step 2: Build and Run Production Environment

```bash
# Navigate to production directory
cd docker/production

# Build and start all services
docker-compose up -d --build

# View all logs
docker-compose logs -f

# View specific service logs
docker-compose logs -f web
docker-compose logs -f nginx
docker-compose logs -f db

# Check service health
docker-compose ps

# Stop all services
docker-compose down

# Complete cleanup
docker-compose down -v --remove-orphans
```

#### Step 3: Pre-deployment Tasks

```bash
# Collect static files
docker-compose run web python manage.py collectstatic --noinput

# Run migrations
docker-compose run web python manage.py migrate

# Create production database tables
docker-compose exec db psql -U django_user -d django_db

# Run tests
docker-compose run web python manage.py test
```

#### Step 4: Access Production

- **Main Site**: http://localhost/
- **Nginx Health**: http://localhost/nginx-health/
- **Django Health**: http://localhost/health/

### Phase 3: Health Check Endpoint

**File**: `core/views.py` (add this)

```python
from django.http import JsonResponse
from django.views.decorators.csrf import csrf_exempt
import datetime

@csrf_exempt
def health_check(request):
    """
    Health check endpoint for Docker/Kubernetes.
    Returns 200 OK if the application is healthy.
    """
    return JsonResponse({
        'status': 'healthy',
        'timestamp': datetime.datetime.now().isoformat(),
        'service': 'django-app',
    })
```

**File**: `core/urls.py` (add this)

```python
from django.urls import path
from . import views

urlpatterns = [
    path('', views.home, name='home'),
    path('about/', views.about, name='about'),
    path('health/', views.health_check, name='health'),
]
```

---

## 🧪 Testing and Debugging

### Lab Environment Testing

```bash
# Run all tests
docker-compose run tests python manage.py test

# Run specific test
docker-compose run tests python manage.py test core.tests

# With verbosity
docker-compose run tests python manage.py test -v 2

# Coverage report
docker-compose run tests python -m pytest --cov=myproject
```

### Debugging Techniques

```bash
# View real-time logs
docker-compose logs -f web

# Enter container shell
docker-compose exec web bash

# Check environment variables
docker-compose exec web env

# Check Django settings
docker-compose exec web python manage.py diffsettings

# Database queries (with debug toolbar)
http://localhost:8000/?show=queries

# PostgreSQL logs
docker-compose logs -f db

# Nginx logs
docker-compose logs -f nginx

# Check network connectivity
docker-compose exec web ping db
docker-compose exec web curl http://nginx:80
```

### Common Debugging Commands

```bash
# Check if PostgreSQL is accepting connections
docker-compose exec db psql -U django_user -d django_db -c "SELECT 1"

# Check Redis
docker-compose exec redis redis-cli ping

# View disk usage
docker system df

# Inspect container
docker inspect django-prod-web

# Check port bindings
docker port django-prod-web

# Resource usage
docker stats
```

---

## 📋 Best Practices

### Security

✅ **Never commit secrets** - Use environment variables  
✅ **Use non-root users** in containers  
✅ **Multi-stage builds** to reduce image size  
✅ **Regular updates** to base images  
✅ **Health checks** for all services  
✅ **Network isolation** between services  
✅ **SSL/TLS** in production  
✅ **Rate limiting** with Nginx  

### Performance

✅ **Gunicorn workers** = (2 × CPU) + 1  
✅ **PostgreSQL connection pooling**  
✅ **Redis caching** for frequent queries  
✅ **Static file optimization**  
✅ **Database indexes**  
✅ **Nginx gzip compression**  
✅ **Database query optimization**  

### Development

✅ **Hot reloading** in lab environment  
✅ **Debug toolbar** for development  
✅ **Environment-specific settings**  
✅ **Docker Compose profiles** for different scenarios  
✅ **Volume mounts** for code development  
✅ **Consistent port mapping**  

### Dockerfile Optimization

✅ **Use .dockerignore**  
✅ **Layer caching** (COPY requirements before code)  
✅ **Multi-stage builds**  
✅ **Alpine images** for smaller size  
✅ **Combine RUN commands**  
✅ **Clean up package caches**  

---

## 🔧 Troubleshooting Guide

### Issue: Container won't start

```bash
# Check logs
docker-compose logs web

# Check build process
docker-compose build --no-cache

# Verify Docker daemon
systemctl status docker

# Check disk space
df -h
```

### Issue: Database connection error

```bash
# Check if DB is running
docker-compose ps db

# Check DB logs
docker-compose logs db

# Verify environment variables
docker-compose exec web env | grep POSTGRES

# Test connection
docker-compose exec web python -c "import psycopg2; psycopg2.connect()"
```

### Issue: Static files not loading

```bash
# Collect static files
docker-compose run web python manage.py collectstatic --noinput

# Check Nginx config
docker-compose exec nginx nginx -t

# Verify volume mount
docker-compose exec web ls -la /app/static
```

### Issue: Port already in use

```bash
# Check what's using the port
lsof -i :8000
lsof -i :80

# Kill the process
kill -9 <PID>

# Or change port in docker-compose.yml
```

### Issue: Permission errors

```bash
# Fix permissions
docker-compose run web chown -R djangouser:djangouser /app

# Check file ownership
docker-compose exec web ls -la /app
```

### Issue: Memory issues

```bash
# Check memory usage
docker stats

# Limit container memory in docker-compose.yml
# Add to service:
# deploy:
#   resources:
#     limits:
#       memory: 512M
```

---

## 📚 Learning Resources

### Docker Learning

**Official Documentation:**
- [Docker Docs](https://docs.docker.com/)
- [Docker Compose Docs](https://docs.docker.com/compose/)
- [Docker Best Practices](https://docs.docker.com/develop best-practices/)

**Tutorials:**
- [Docker Get Started](https://docs.docker.com/get-started/)
- [Docker Compose Tutorial](https://docs.docker.com/compose/gettingstarted/)

**Books:**
- "Docker Deep Dive" by Nigel Poulton
- "The Docker Book" by James Turnbull

**YouTube Channels:**
- Docker Official Channel
- TechWorld with Nana
- FreeCodeCamp

### Django + Docker

**Tutorials:**
- [Django Docker Tutorial](https://docs.djangoproject.com/en/stable/howto/deployment/docker/)
- [Django + Docker + Nginx](https://www.ssdnodes.com/blog/deploy-django-with-docker-and-nginx/)

**GitHub Repositories:**
- [Django Docker Template](https://github.com/tjhop/django-docker)
- [Django Docker Nginx Gunicorn](https://github.com/codingforentrepreneurs/Django-Docker-Nginx-Gunicorn)

### PostgreSQL

**Documentation:**
- [PostgreSQL Docs](https://www.postgresql.org/docs/)
- [PostgreSQL Docker Image](https://hub.docker.com/_/postgres)

**Tutorials:**
- [PostgreSQL Tutorial](https://www.postgresqltutorial.com/)

### Nginx

**Documentation:**
- [Nginx Docs](https://nginx.org/en/docs/)
- [Nginx Tutorial](https://digitalocean.com/community/tutorial series/nginx)

**Configuration Examples:**
- [Nginx Config Examples](https://www.nginx.com/resources/wiki/start examples/)

### Practice Projects

1. **Simple Blog**: Dockerize a Django blog with PostgreSQL
2. **E-commerce**: Add Redis for caching and Celery for tasks
3. **API Service**: Create a REST API with Docker
4. **Multi-container App**: Add monitoring (Prometheus + Grafana)
5. **CI/CD Pipeline**: Integrate with GitHub Actions

### Advanced Topics

- **Docker Swarm**: Container orchestration
- **Kubernetes**: Production-grade orchestration
- **CI/CD with Docker**: Automated testing and deployment
- **Docker Security**: Scanning and best practices
- **Monitoring**: Prometheus, Grafana, ELK Stack
- **Service Mesh**: Istio, Linkerd

### Cheat Sheet

```bash
# Quick Start Lab
cd docker/lab && docker-compose up -d

# Quick Start Production
cd docker/production && docker-compose up -d

# Common Operations
docker-compose up -d          # Start
docker-compose down           # Stop
docker-compose logs -f        # Logs
docker-compose restart        # Restart
docker-compose ps             # Status

# Development
docker-compose run shell      # Django shell
docker-compose exec web bash  # Enter container

# Cleanup
docker system prune -a        # Remove all unused data
```

---

## 🎓 Next Steps

1. **Start with Lab Environment**: Get comfortable with Docker basics
2. **Experiment**: Modify settings, add features, break things
3. **Move to Production**: Understand the differences
4. **Add Features**: Redis, Celery, monitoring
5. **Deploy**: Use cloud providers (AWS, GCP, Azure)
6. **Learn Orchestration**: Docker Swarm or Kubernetes
7. **CI/CD**: Automate your deployment pipeline

---

## 📝 Summary

This guide provides a complete Docker setup for your Django application with:

✅ **Lab Environment**: For learning and development  
✅ **Production Environment**: For live deployments  
✅ **PostgreSQL**: Production-ready database  
✅ **Nginx**: Reverse proxy and static file serving  
✅ **Comprehensive Documentation**: For learning and reference  
✅ **Best Practices**: Security, performance, and maintainability  

**Remember**: Docker is a powerful tool, but it takes practice. Start small, experiment, and gradually add complexity. Good luck with your full-stack development journey! 🚀

---

*Last Updated: March 2026*  
*Author: Your Full Stack Learning Journey*  
*Version: 1.0*
