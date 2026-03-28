# 📘 Django Additional Resources — Cheat Sheets & Quick Reference

A comprehensive quick-reference guide for everything covered in Weeks 1–7.

---

## 🔧 Django Management Commands

### Project Setup
```bash
django-admin startproject myproject .     # Create project in current dir
python manage.py startapp appname         # Create new app
python manage.py runserver                # Start dev server (port 8000)
python manage.py runserver 0.0.0.0:8080   # Custom host and port
```

### Database
```bash
python manage.py makemigrations           # Create migration files
python manage.py makemigrations appname   # For a specific app
python manage.py migrate                  # Apply all migrations
python manage.py migrate appname 0003     # Migrate to specific version
python manage.py showmigrations           # List migration status
python manage.py sqlmigrate appname 0001  # Show SQL for a migration
python manage.py dbshell                  # Open database shell
```

### Admin & Users
```bash
python manage.py createsuperuser          # Create admin user
python manage.py changepassword username  # Change user password
```

### Shell & Testing
```bash
python manage.py shell                    # Django Python shell
python manage.py test                     # Run all tests
python manage.py test appname             # Test specific app
python manage.py test appname.tests.TestClass.test_method  # Single test
python manage.py test -v 2                # Verbose output
```

### Static Files & Checks
```bash
python manage.py collectstatic            # Gather static files
python manage.py check                    # System check
python manage.py check --deploy           # Production security check
```

### Data Management
```bash
python manage.py dumpdata appname > data.json    # Export data
python manage.py loaddata data.json              # Import data
python manage.py flush                           # Delete all data
```

---

## 📁 URL Patterns Cheat Sheet

```python
from django.urls import path, include, re_path

urlpatterns = [
    # Basic
    path('', views.home, name='home'),
    path('about/', views.about, name='about'),

    # With parameters
    path('post/<int:pk>/', views.post_detail, name='post_detail'),
    path('post/<slug:slug>/', views.post_detail, name='post_detail_slug'),
    path('user/<str:username>/', views.profile, name='profile'),
    path('archive/<int:year>/<int:month>/', views.archive, name='archive'),

    # Include app URLs
    path('blog/', include('blog.urls')),
    path('api/', include('api.urls')),

    # CBV
    path('posts/', views.PostListView.as_view(), name='post_list'),

    # Regex (when path() isn't enough)
    re_path(r'^articles/(?P<year>[0-9]{4})/$', views.year_archive),
]
```

### URL Parameter Types
| Converter | Example | Matches |
|-----------|---------|---------|
| `<int:pk>` | `post/42/` | Positive integers |
| `<str:name>` | `user/john/` | Non-empty string (no `/`) |
| `<slug:slug>` | `post/my-first-post/` | Letters, numbers, hyphens, underscores |
| `<uuid:id>` | `item/075194d3-.../` | UUID format |
| `<path:rest>` | `files/docs/readme.md` | Any string including `/` |

### Reverse URLs
```python
# In views
from django.urls import reverse
url = reverse('core:post_detail', kwargs={'pk': 1})
url = reverse('core:post_list') + '?page=2'

# In templates
{% url 'core:home' %}
{% url 'core:post_detail' post.pk %}
{% url 'core:archive' year=2024 month=6 %}
```

---

## 🗃️ Models & ORM Cheat Sheet

### Field Types
```python
from django.db import models

class Example(models.Model):
    # Text
    name = models.CharField(max_length=200)
    bio = models.TextField(blank=True)
    slug = models.SlugField(unique=True)

    # Numbers
    age = models.IntegerField()
    price = models.DecimalField(max_digits=10, decimal_places=2)
    rating = models.FloatField()

    # Boolean
    is_active = models.BooleanField(default=True)

    # Date/Time
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)
    birthday = models.DateField(null=True, blank=True)

    # File/Image
    document = models.FileField(upload_to='documents/')
    avatar = models.ImageField(upload_to='avatars/')

    # Email/URL
    email = models.EmailField()
    website = models.URLField(blank=True)

    # Choices
    STATUS_CHOICES = [('draft', 'Draft'), ('published', 'Published')]
    status = models.CharField(max_length=10, choices=STATUS_CHOICES, default='draft')

    # JSON
    metadata = models.JSONField(default=dict)
```

### Relationships
```python
# One-to-Many (ForeignKey)
author = models.ForeignKey(User, on_delete=models.CASCADE, related_name='posts')

# Many-to-Many
tags = models.ManyToManyField('Tag', blank=True, related_name='posts')

# One-to-One
profile = models.OneToOneField(User, on_delete=models.CASCADE)

# on_delete options:
# CASCADE     — Delete related objects
# PROTECT     — Prevent deletion
# SET_NULL    — Set to NULL (requires null=True)
# SET_DEFAULT — Set to default value
# DO_NOTHING  — Do nothing (not recommended)
```

### QuerySet Operations
```python
# CREATE
post = Post.objects.create(title='New', content='...', author=user)
post = Post(title='New', content='...')
post.save()

# READ
Post.objects.all()                              # All posts
Post.objects.get(pk=1)                          # Single by PK (raises DoesNotExist)
Post.objects.filter(status='published')         # Filter
Post.objects.exclude(status='draft')            # Exclude
Post.objects.first()                            # First result
Post.objects.last()                             # Last result

# FILTER LOOKUPS
Post.objects.filter(title__contains='django')         # Case-sensitive contains
Post.objects.filter(title__icontains='django')        # Case-insensitive
Post.objects.filter(title__startswith='How')           # Starts with
Post.objects.filter(title__endswith='?')               # Ends with
Post.objects.filter(created_at__year=2024)             # By year
Post.objects.filter(created_at__gte=start_date)       # Greater than or equal
Post.objects.filter(created_at__range=(start, end))   # Date range
Post.objects.filter(category__name='Django')           # Follow FK
Post.objects.filter(tags__name__in=['python', 'django'])  # In list
Post.objects.filter(title__isnull=False)               # Not null

# COMPLEX QUERIES
from django.db.models import Q
Post.objects.filter(Q(title__icontains='django') | Q(content__icontains='django'))
Post.objects.filter(Q(status='published') & ~Q(author=user))

# ORDER
Post.objects.order_by('-created_at')            # Newest first
Post.objects.order_by('title', '-created_at')   # Multiple fields

# AGGREGATE
from django.db.models import Count, Avg, Sum, Max, Min
Post.objects.count()
Post.objects.aggregate(avg_rating=Avg('rating'))
Post.objects.values('category').annotate(count=Count('id'))

# UPDATE
Post.objects.filter(pk=1).update(title='Updated')
post.title = 'Updated'
post.save()

# DELETE
post.delete()
Post.objects.filter(status='draft').delete()

# OPTIMIZATION
Post.objects.select_related('author', 'category')     # JOIN for FK
Post.objects.prefetch_related('tags', 'comments')      # Separate query for M2M
Post.objects.only('title', 'created_at')               # Load specific fields
Post.objects.defer('content')                          # Skip specific fields

# CHAINING
Post.objects.filter(
    status='published'
).select_related(
    'author'
).prefetch_related(
    'tags'
).order_by(
    '-created_at'
)[:10]
```

---

## 📄 Template Tags & Filters Cheat Sheet

### Variables
```html
{{ variable }}
{{ post.title }}
{{ user.username }}
{{ post.created_at|date:"M d, Y" }}
```

### Tags
```html
{% if condition %}...{% elif %}...{% else %}...{% endif %}
{% for item in list %}...{% empty %}...{% endfor %}
{% block name %}...{% endblock %}
{% extends "base.html" %}
{% include "partial.html" %}
{% include "partial.html" with title="Hello" %}
{% url 'core:home' %}
{% url 'core:post_detail' post.pk %}
{% csrf_token %}
{% load static %}
{% static 'core/css/style.css' %}
{% load cache %}
{% cache 300 fragment_name %}...{% endcache %}
{% comment %}...{% endcomment %}
{% now "Y" %}
{% spaceless %}...{% endspaceless %}
{% with total=count|add:5 %}{{ total }}{% endwith %}
```

### Filters
```html
{{ value|default:"nothing" }}       <!-- Default if empty -->
{{ value|default_if_none:"N/A" }}   <!-- Default if None -->
{{ text|truncatewords:30 }}         <!-- Truncate to 30 words -->
{{ text|truncatechars:100 }}        <!-- Truncate to 100 chars -->
{{ text|linebreaks }}               <!-- \n to <p> and <br> -->
{{ text|linebreaksbr }}             <!-- \n to <br> only -->
{{ text|striptags }}                <!-- Remove HTML tags -->
{{ text|escape }}                   <!-- Escape HTML -->
{{ text|safe }}                     <!-- Mark as safe HTML -->
{{ text|title }}                    <!-- Title Case -->
{{ text|upper }}                    <!-- UPPERCASE -->
{{ text|lower }}                    <!-- lowercase -->
{{ text|slugify }}                  <!-- slug-format -->
{{ text|wordcount }}                <!-- Count words -->
{{ list|length }}                   <!-- Length of list -->
{{ list|join:", " }}                <!-- Join list items -->
{{ list|first }}                    <!-- First item -->
{{ list|last }}                     <!-- Last item -->
{{ number|add:5 }}                  <!-- Add 5 -->
{{ number|floatformat:2 }}          <!-- 2 decimal places -->
{{ date|date:"F d, Y" }}           <!-- Format date -->
{{ date|timesince }}                <!-- "3 days ago" -->
{{ date|timeuntil }}                <!-- "in 2 hours" -->
{{ value|yesno:"Yes,No,Maybe" }}   <!-- Boolean display -->
{{ dict|dictsort:"name" }}          <!-- Sort dict list -->
{{ text|pluralize }}                <!-- Add "s" if plural -->
{{ count|pluralize:"y,ies" }}       <!-- Custom plural -->
```

### Date Format Codes
| Code | Example | Description |
|------|---------|-------------|
| `d` | 01–31 | Day (zero-padded) |
| `j` | 1–31 | Day (no padding) |
| `D` | Mon | Day abbreviation |
| `l` | Monday | Full day name |
| `m` | 01–12 | Month (zero-padded) |
| `n` | 1–12 | Month (no padding) |
| `M` | Jan | Month abbreviation |
| `F` | January | Full month name |
| `y` | 24 | Two-digit year |
| `Y` | 2024 | Four-digit year |
| `H` | 00–23 | Hour (24-hr) |
| `h` | 01–12 | Hour (12-hr) |
| `i` | 00–59 | Minutes |
| `s` | 00–59 | Seconds |
| `A` | AM/PM | AM/PM |

---

## 🔐 Authentication Cheat Sheet

### Views
```python
from django.contrib.auth import login, logout, authenticate
from django.contrib.auth.decorators import login_required
from django.contrib.auth.mixins import LoginRequiredMixin, UserPassesTestMixin

# FBV decorator
@login_required
def dashboard(request):
    ...

# CBV mixin
class DashboardView(LoginRequiredMixin, TemplateView):
    template_name = 'dashboard.html'
    login_url = '/accounts/login/'  # Optional: custom login URL
```

### URL Patterns
```python
# Using Django's built-in auth views
from django.contrib.auth import views as auth_views

urlpatterns = [
    path('login/', auth_views.LoginView.as_view(template_name='accounts/login.html'), name='login'),
    path('logout/', auth_views.LogoutView.as_view(), name='logout'),
    path('password-change/', auth_views.PasswordChangeView.as_view(), name='password_change'),
    path('password-change/done/', auth_views.PasswordChangeDoneView.as_view(), name='password_change_done'),
    path('password-reset/', auth_views.PasswordResetView.as_view(), name='password_reset'),
    path('password-reset/done/', auth_views.PasswordResetDoneView.as_view(), name='password_reset_done'),
    path('password-reset/<uidb64>/<token>/', auth_views.PasswordResetConfirmView.as_view(), name='password_reset_confirm'),
    path('password-reset/complete/', auth_views.PasswordResetCompleteView.as_view(), name='password_reset_complete'),
]
```

### Settings
```python
LOGIN_REDIRECT_URL = 'core:home'
LOGOUT_REDIRECT_URL = 'core:home'
LOGIN_URL = 'login'
```

### Template Checks
```html
{% if user.is_authenticated %}
    Welcome, {{ user.username }}!
    <a href="{% url 'logout' %}">Logout</a>
{% else %}
    <a href="{% url 'login' %}">Login</a>
{% endif %}

{% if user.is_staff %}
    <a href="{% url 'admin:index' %}">Admin</a>
{% endif %}

{% if user.is_superuser %}
    <!-- Superuser only content -->
{% endif %}

{% if perms.core.add_post %}
    <a href="{% url 'core:post_create' %}">New Post</a>
{% endif %}
```

---

## 🌐 Django REST Framework Cheat Sheet

### Serializers
```python
from rest_framework import serializers

# Basic
class PostSerializer(serializers.ModelSerializer):
    class Meta:
        model = Post
        fields = '__all__'                    # All fields
        fields = ['id', 'title', 'content']   # Specific fields
        exclude = ['author']                   # Exclude fields
        read_only_fields = ['created_at']      # Read-only

# Nested
class PostSerializer(serializers.ModelSerializer):
    author = serializers.StringRelatedField()          # Returns __str__
    category = CategorySerializer(read_only=True)       # Nested object
    comments = CommentSerializer(many=True, read_only=True)  # Nested list
```

### Views
```python
from rest_framework import generics, viewsets

# Generic views
class PostList(generics.ListCreateAPIView):          # GET list, POST create
class PostDetail(generics.RetrieveUpdateDestroyAPIView):  # GET, PUT, DELETE

# ViewSet (all CRUD in one class)
class PostViewSet(viewsets.ModelViewSet):
    queryset = Post.objects.all()
    serializer_class = PostSerializer
```

### Router
```python
from rest_framework.routers import DefaultRouter

router = DefaultRouter()
router.register(r'posts', PostViewSet)

urlpatterns = [
    path('api/', include(router.urls)),
]
```

### Permissions
```python
from rest_framework.permissions import (
    AllowAny,                    # Anyone
    IsAuthenticated,             # Logged-in users
    IsAdminUser,                 # Staff users
    IsAuthenticatedOrReadOnly,   # Logged in = write, anonymous = read
)

class PostViewSet(viewsets.ModelViewSet):
    permission_classes = [IsAuthenticatedOrReadOnly]
```

---

## 🧪 Testing Cheat Sheet

### Assertions
```python
from django.test import TestCase

# Value assertions
self.assertEqual(a, b)               # a == b
self.assertNotEqual(a, b)            # a != b
self.assertTrue(x)                   # x is True
self.assertFalse(x)                  # x is False
self.assertIsNone(x)                 # x is None
self.assertIsNotNone(x)              # x is not None
self.assertIn(a, b)                  # a in b
self.assertNotIn(a, b)              # a not in b
self.assertIsInstance(a, MyClass)    # isinstance(a, MyClass)

# Response assertions
self.assertEqual(response.status_code, 200)
self.assertTemplateUsed(response, 'core/home.html')
self.assertContains(response, 'Welcome')
self.assertNotContains(response, 'Error')
self.assertRedirects(response, '/login/')
self.assertFormError(response, 'form', 'title', 'This field is required.')

# Count assertions
self.assertEqual(Post.objects.count(), 5)
self.assertQuerySetEqual(qs, ['Post 1', 'Post 2'], transform=str)
```

### Test Client
```python
# GET request
response = self.client.get('/posts/')
response = self.client.get(reverse('core:post_list'))
response = self.client.get('/posts/', {'page': 2})  # Query params

# POST request
response = self.client.post('/posts/new/', {
    'title': 'New Post',
    'content': 'Content here',
})

# Login
self.client.login(username='test', password='pass123')
self.client.force_login(user)  # Skip password check

# Logout
self.client.logout()

# Follow redirects
response = self.client.post('/posts/new/', data, follow=True)
```

---

## ⚙️ Settings Quick Reference

### Essential Settings
```python
# Security
SECRET_KEY = config('SECRET_KEY')
DEBUG = config('DEBUG', default=False, cast=bool)
ALLOWED_HOSTS = ['localhost', '127.0.0.1', 'yourdomain.com']

# Apps
INSTALLED_APPS = [
    'django.contrib.admin',
    'django.contrib.auth',
    'django.contrib.contenttypes',
    'django.contrib.sessions',
    'django.contrib.messages',
    'django.contrib.staticfiles',
    # Third-party
    'rest_framework',
    'debug_toolbar',
    # Local
    'core',
    'accounts',
]

# Database
DATABASES = {
    'default': {
        'ENGINE': 'django.db.backends.sqlite3',  # or postgresql
        'NAME': BASE_DIR / 'db.sqlite3',
    }
}

# Templates
TEMPLATES = [{
    'BACKEND': 'django.template.backends.django.DjangoTemplates',
    'DIRS': [BASE_DIR / 'templates'],
    'APP_DIRS': True,
    'OPTIONS': {
        'context_processors': [
            'django.template.context_processors.debug',
            'django.template.context_processors.request',
            'django.contrib.auth.context_processors.auth',
            'django.contrib.messages.context_processors.messages',
        ],
    },
}]

# Static & Media
STATIC_URL = '/static/'
STATIC_ROOT = BASE_DIR / 'staticfiles'
STATICFILES_DIRS = [BASE_DIR / 'static']
MEDIA_URL = '/media/'
MEDIA_ROOT = BASE_DIR / 'media'

# Auth
LOGIN_REDIRECT_URL = 'core:home'
LOGOUT_REDIRECT_URL = 'core:home'
LOGIN_URL = 'login'

# Email (development)
EMAIL_BACKEND = 'django.core.mail.backends.console.EmailBackend'

# Email (production with SMTP)
# EMAIL_BACKEND = 'django.core.mail.backends.smtp.EmailBackend'
# EMAIL_HOST = 'smtp.gmail.com'
# EMAIL_PORT = 587
# EMAIL_USE_TLS = True
# EMAIL_HOST_USER = config('EMAIL_USER')
# EMAIL_HOST_PASSWORD = config('EMAIL_PASSWORD')

# Internationalization
LANGUAGE_CODE = 'en-us'
TIME_ZONE = 'UTC'
USE_I18N = True
USE_TZ = True
```

---

## 📂 Project Structure Template

```
project_root/
├── manage.py
├── requirements.txt
├── .env                    # Environment variables (NEVER commit)
├── .gitignore
├── README.md
├── myproject/              # Project configuration
│   ├── __init__.py
│   ├── settings.py
│   ├── urls.py
│   ├── wsgi.py
│   └── asgi.py
├── core/                   # Main app
│   ├── __init__.py
│   ├── admin.py
│   ├── apps.py
│   ├── forms.py
│   ├── models.py
│   ├── tests.py
│   ├── urls.py
│   ├── views.py
│   ├── serializers.py      # DRF serializers
│   ├── api_views.py        # API views
│   ├── api_urls.py         # API URL patterns
│   ├── mixins.py           # Custom mixins
│   ├── signals.py          # Signal handlers
│   ├── context_processors.py
│   ├── management/
│   │   └── commands/       # Custom management commands
│   │       └── seed_data.py
│   ├── templatetags/       # Custom template tags
│   │   ├── __init__.py
│   │   └── core_tags.py
│   ├── templates/
│   │   └── core/
│   │       ├── base.html
│   │       ├── home.html
│   │       └── ...
│   ├── static/
│   │   └── core/
│   │       ├── css/
│   │       ├── js/
│   │       └── images/
│   └── migrations/
│       └── __init__.py
├── templates/              # Project-level templates
│   ├── base.html
│   ├── 404.html
│   └── 500.html
├── static/                 # Project-level static files
│   ├── css/
│   ├── js/
│   └── images/
└── media/                  # User uploads (NEVER commit)
    ├── avatars/
    └── documents/
```

---

## 🔗 Useful Django Packages

| Package | Purpose | Install |
|---------|---------|---------|
| `djangorestframework` | REST APIs | `pip install djangorestframework` |
| `django-debug-toolbar` | Query debugging | `pip install django-debug-toolbar` |
| `django-allauth` | Social authentication | `pip install django-allauth` |
| `django-crispy-forms` | Beautiful forms | `pip install django-crispy-forms` |
| `django-filter` | QuerySet filtering | `pip install django-filter` |
| `django-extensions` | Shell plus, model graphs | `pip install django-extensions` |
| `django-cors-headers` | CORS for APIs | `pip install django-cors-headers` |
| `celery` | Background tasks | `pip install celery` |
| `django-storages` | Cloud file storage | `pip install django-storages` |
| `Pillow` | Image processing | `pip install Pillow` |
| `python-decouple` | Environment variables | `pip install python-decouple` |
| `whitenoise` | Static file serving | `pip install whitenoise` |
| `gunicorn` | Production WSGI server | `pip install gunicorn` |
| `coverage` | Test coverage | `pip install coverage` |

---

## 🐛 Common Errors & Fixes

| Error | Cause | Fix |
|-------|-------|-----|
| `TemplateDoesNotExist` | Wrong template path | Check `TEMPLATES DIRS` and file location |
| `NoReverseMatch` | Wrong URL name | Check `name=` in `urls.py` and `app_name` |
| `RelatedObjectDoesNotExist` | Missing related object | Use `hasattr()` or `try/except` |
| `IntegrityError: NOT NULL` | Missing required field | Add `null=True` or provide default |
| `OperationalError: no such table` | Missing migration | Run `makemigrations` + `migrate` |
| `ImproperlyConfigured` | Missing setting | Check `settings.py` for the setting |
| `CSRF verification failed` | Missing CSRF token | Add `{% csrf_token %}` in forms |
| `DisallowedHost` | Wrong `ALLOWED_HOSTS` | Add your domain to `ALLOWED_HOSTS` |
| `Static files not loading` | Wrong `STATIC_URL` | Check `{% load static %}` and paths |
| `Permission denied` | Missing authentication | Add `@login_required` or check perms |
