# 📘 Week 6: Testing, Static Files & Performance

## 🎯 Learning Objectives
By the end of this week, you will:
- Write unit tests for models, views, and forms
- Use Django's test client to simulate requests
- Set up static files (CSS, JavaScript, images) properly
- Use Bootstrap for responsive styling
- Optimize database queries and view performance
- Implement caching strategies

---

## 📅 Day 1: Introduction to Django Testing

### Why Test?
- Catch bugs before users do
- Refactor with confidence
- Document expected behavior
- Django makes testing easy with built-in tools

### Your First Test

```python
# core/tests.py

from django.test import TestCase
from django.urls import reverse

class HomePageTest(TestCase):
    """Test the home page view."""

    def test_home_page_returns_200(self):
        """Home page should return HTTP 200."""
        response = self.client.get(reverse('core:home'))
        self.assertEqual(response.status_code, 200)

    def test_home_page_uses_correct_template(self):
        """Home page should use home.html template."""
        response = self.client.get(reverse('core:home'))
        self.assertTemplateUsed(response, 'core/home.html')

    def test_home_page_contains_title(self):
        """Home page should contain the title text."""
        response = self.client.get(reverse('core:home'))
        self.assertContains(response, 'Welcome')
```

### Run Tests

```bash
# Run all tests
python manage.py test

# Run tests for a specific app
python manage.py test core

# Run a specific test class
python manage.py test core.tests.HomePageTest

# Run a specific test method
python manage.py test core.tests.HomePageTest.test_home_page_returns_200

# Run with verbosity
python manage.py test -v 2
```

---

## 📅 Day 2: Testing Models

```python
# core/tests.py

from django.test import TestCase
from django.contrib.auth.models import User
from .models import Post, Category, Comment


class CategoryModelTest(TestCase):
    """Test the Category model."""

    def setUp(self):
        """Create test data — runs before each test method."""
        self.category = Category.objects.create(
            name='Django',
            slug='django'
        )

    def test_category_creation(self):
        """Category should be created with correct attributes."""
        self.assertEqual(self.category.name, 'Django')
        self.assertEqual(self.category.slug, 'django')

    def test_category_str(self):
        """Category __str__ should return its name."""
        self.assertEqual(str(self.category), 'Django')


class PostModelTest(TestCase):
    """Test the Post model."""

    def setUp(self):
        self.user = User.objects.create_user(
            username='testuser',
            password='testpass123'
        )
        self.category = Category.objects.create(
            name='Python',
            slug='python'
        )
        self.post = Post.objects.create(
            title='Test Post',
            content='This is test content.',
            author=self.user,
            category=self.category
        )

    def test_post_creation(self):
        self.assertEqual(self.post.title, 'Test Post')
        self.assertEqual(self.post.author.username, 'testuser')

    def test_post_str(self):
        self.assertEqual(str(self.post), 'Test Post')

    def test_post_has_created_date(self):
        """Post should auto-set created_at."""
        self.assertIsNotNone(self.post.created_at)

    def test_post_ordering(self):
        """Posts should be ordered by -created_at by default."""
        post2 = Post.objects.create(
            title='Second Post',
            content='More content.',
            author=self.user,
            category=self.category
        )
        posts = Post.objects.all()
        self.assertEqual(posts[0], post2)  # Newest first

    def test_post_absolute_url(self):
        """get_absolute_url should return the post detail URL."""
        url = self.post.get_absolute_url()
        self.assertEqual(url, f'/post/{self.post.pk}/')


class CommentModelTest(TestCase):
    """Test the Comment model."""

    def setUp(self):
        self.user = User.objects.create_user(
            username='commenter',
            password='testpass123'
        )
        self.category = Category.objects.create(name='Test', slug='test')
        self.post = Post.objects.create(
            title='Commented Post',
            content='Content here.',
            author=self.user,
            category=self.category
        )
        self.comment = Comment.objects.create(
            post=self.post,
            author='Visitor',
            body='Great post!'
        )

    def test_comment_creation(self):
        self.assertEqual(self.comment.body, 'Great post!')
        self.assertEqual(self.comment.post, self.post)

    def test_comment_str(self):
        expected = "Comment by Visitor on Commented Post"
        self.assertEqual(str(self.comment), expected)
```

---

## 📅 Day 3: Testing Views & Forms

### Testing Views

```python
class PostListViewTest(TestCase):
    """Test the post list view."""

    def setUp(self):
        self.user = User.objects.create_user('testuser', password='pass123')
        self.category = Category.objects.create(name='Test', slug='test')
        # Create 15 posts for pagination testing
        for i in range(15):
            Post.objects.create(
                title=f'Post {i}',
                content=f'Content {i}',
                author=self.user,
                category=self.category
            )

    def test_post_list_view_status(self):
        response = self.client.get(reverse('core:post_list'))
        self.assertEqual(response.status_code, 200)

    def test_post_list_pagination(self):
        """Should paginate with 5 posts per page."""
        response = self.client.get(reverse('core:post_list'))
        self.assertTrue(response.context['is_paginated'])
        self.assertEqual(len(response.context['posts']), 5)

    def test_post_list_second_page(self):
        response = self.client.get(reverse('core:post_list') + '?page=2')
        self.assertEqual(response.status_code, 200)
        self.assertEqual(len(response.context['posts']), 5)


class PostCreateViewTest(TestCase):
    """Test the post create view."""

    def setUp(self):
        self.user = User.objects.create_user('testuser', password='pass123')
        self.category = Category.objects.create(name='Test', slug='test')

    def test_create_view_requires_login(self):
        """Anonymous users should be redirected to login."""
        response = self.client.get(reverse('core:post_create'))
        self.assertEqual(response.status_code, 302)
        self.assertIn('login', response.url)

    def test_create_view_logged_in(self):
        """Logged-in users should see the create form."""
        self.client.login(username='testuser', password='pass123')
        response = self.client.get(reverse('core:post_create'))
        self.assertEqual(response.status_code, 200)

    def test_create_post_success(self):
        """Submitting valid data should create a post."""
        self.client.login(username='testuser', password='pass123')
        response = self.client.post(reverse('core:post_create'), {
            'title': 'New Post',
            'content': 'New content here.',
            'category': self.category.pk,
        })
        self.assertEqual(Post.objects.count(), 1)
        self.assertEqual(Post.objects.first().author, self.user)

    def test_create_post_invalid(self):
        """Submitting empty title should show errors."""
        self.client.login(username='testuser', password='pass123')
        response = self.client.post(reverse('core:post_create'), {
            'title': '',
            'content': 'No title.',
            'category': self.category.pk,
        })
        self.assertEqual(Post.objects.count(), 0)
        self.assertFormError(response, 'form', 'title', 'This field is required.')
```

### Testing Forms

```python
from .forms import PostForm, ContactForm

class PostFormTest(TestCase):
    """Test the PostForm."""

    def setUp(self):
        self.category = Category.objects.create(name='Test', slug='test')

    def test_valid_form(self):
        data = {
            'title': 'Valid Post',
            'content': 'Some content.',
            'category': self.category.pk,
        }
        form = PostForm(data=data)
        self.assertTrue(form.is_valid())

    def test_blank_title_invalid(self):
        data = {
            'title': '',
            'content': 'Some content.',
            'category': self.category.pk,
        }
        form = PostForm(data=data)
        self.assertFalse(form.is_valid())
        self.assertIn('title', form.errors)

    def test_title_max_length(self):
        data = {
            'title': 'x' * 201,  # Exceeds max_length=200
            'content': 'Some content.',
            'category': self.category.pk,
        }
        form = PostForm(data=data)
        self.assertFalse(form.is_valid())


class ContactFormTest(TestCase):
    """Test the ContactForm."""

    def test_valid_contact_form(self):
        data = {
            'name': 'John',
            'email': 'john@example.com',
            'subject': 'Hello',
            'message': 'Test message',
        }
        form = ContactForm(data=data)
        self.assertTrue(form.is_valid())

    def test_invalid_email(self):
        data = {
            'name': 'John',
            'email': 'not-an-email',
            'subject': 'Hello',
            'message': 'Test message',
        }
        form = ContactForm(data=data)
        self.assertFalse(form.is_valid())
        self.assertIn('email', form.errors)
```

---

## 📅 Day 4: Static Files Setup

### Directory Structure

```
core/
├── static/
│   └── core/
│       ├── css/
│       │   └── style.css
│       ├── js/
│       │   └── main.js
│       └── images/
│           └── logo.png
├── templates/
│   └── core/
│       ├── base.html
│       └── ...
```

### Settings Configuration

```python
# myproject/settings.py

# URL prefix for static files
STATIC_URL = '/static/'

# Where collectstatic gathers files for production
STATIC_ROOT = BASE_DIR / 'staticfiles'

# Additional directories to search for static files
STATICFILES_DIRS = [
    BASE_DIR / 'static',  # Project-level static files
]
```

### Using Static Files in Templates

**`core/templates/core/base.html`:**
```html
{% load static %}
<!DOCTYPE html>
<html lang="en">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>{% block title %}My Django Site{% endblock %}</title>

    <!-- Bootstrap CSS (CDN) -->
    <link href="https://cdn.jsdelivr.net/npm/bootstrap@5.3.0/dist/css/bootstrap.min.css"
          rel="stylesheet">

    <!-- Custom CSS -->
    <link rel="stylesheet" href="{% static 'core/css/style.css' %}">

    {% block extra_css %}{% endblock %}
</head>
<body>
    <!-- Navigation -->
    <nav class="navbar navbar-expand-lg navbar-dark bg-dark">
        <div class="container">
            <a class="navbar-brand" href="{% url 'core:home' %}">
                <img src="{% static 'core/images/logo.png' %}" alt="Logo" height="30">
                My Blog
            </a>
            <button class="navbar-toggler" type="button" data-bs-toggle="collapse"
                    data-bs-target="#navbarNav">
                <span class="navbar-toggler-icon"></span>
            </button>
            <div class="collapse navbar-collapse" id="navbarNav">
                <ul class="navbar-nav me-auto">
                    <li class="nav-item">
                        <a class="nav-link" href="{% url 'core:home' %}">Home</a>
                    </li>
                    <li class="nav-item">
                        <a class="nav-link" href="{% url 'core:about' %}">About</a>
                    </li>
                    <li class="nav-item">
                        <a class="nav-link" href="{% url 'core:post_list' %}">Blog</a>
                    </li>
                </ul>
                <ul class="navbar-nav">
                    {% if user.is_authenticated %}
                        <li class="nav-item">
                            <span class="nav-link">Hello, {{ user.username }}</span>
                        </li>
                        <li class="nav-item">
                            <a class="nav-link" href="{% url 'logout' %}">Logout</a>
                        </li>
                    {% else %}
                        <li class="nav-item">
                            <a class="nav-link" href="{% url 'login' %}">Login</a>
                        </li>
                    {% endif %}
                </ul>
            </div>
        </div>
    </nav>

    <!-- Messages -->
    {% if messages %}
    <div class="container mt-3">
        {% for message in messages %}
        <div class="alert alert-{{ message.tags }} alert-dismissible fade show">
            {{ message }}
            <button type="button" class="btn-close" data-bs-dismiss="alert"></button>
        </div>
        {% endfor %}
    </div>
    {% endif %}

    <!-- Main Content -->
    <main class="container my-4">
        {% block content %}{% endblock %}
    </main>

    <!-- Footer -->
    <footer class="bg-dark text-light py-4 mt-5">
        <div class="container text-center">
            <p>&copy; {{ current_year }} My Django Blog. Built with Django.</p>
        </div>
    </footer>

    <!-- Bootstrap JS -->
    <script src="https://cdn.jsdelivr.net/npm/bootstrap@5.3.0/dist/js/bootstrap.bundle.min.js"></script>

    <!-- Custom JS -->
    <script src="{% static 'core/js/main.js' %}"></script>

    {% block extra_js %}{% endblock %}
</body>
</html>
```

### Custom CSS

**`core/static/core/css/style.css`:**
```css
/* ===== Custom Styles ===== */

/* Typography */
body {
    font-family: 'Segoe UI', Tahoma, Geneva, Verdana, sans-serif;
    line-height: 1.7;
    color: #333;
}

h1, h2, h3 {
    color: #2c3e50;
    margin-bottom: 1rem;
}

/* Post Cards */
.post-card {
    border: 1px solid #e0e0e0;
    border-radius: 8px;
    padding: 1.5rem;
    margin-bottom: 1.5rem;
    transition: box-shadow 0.3s ease;
    background: #fff;
}

.post-card:hover {
    box-shadow: 0 4px 12px rgba(0, 0, 0, 0.1);
}

.post-card h2 a {
    text-decoration: none;
    color: #2c3e50;
}

.post-card h2 a:hover {
    color: #3498db;
}

.post-meta {
    color: #7f8c8d;
    font-size: 0.9rem;
    margin-bottom: 0.5rem;
}

/* Tags */
.tag {
    display: inline-block;
    background: #3498db;
    color: white;
    padding: 2px 10px;
    border-radius: 12px;
    font-size: 0.8rem;
    margin-right: 4px;
}

/* Sidebar */
.sidebar {
    background: #f8f9fa;
    padding: 1.5rem;
    border-radius: 8px;
}

.sidebar h3 {
    font-size: 1.1rem;
    border-bottom: 2px solid #3498db;
    padding-bottom: 0.5rem;
}

/* Forms */
.form-group {
    margin-bottom: 1rem;
}

.form-group label {
    font-weight: 600;
    margin-bottom: 0.3rem;
    display: block;
}

.btn-primary {
    background-color: #3498db;
    border-color: #3498db;
}

.btn-primary:hover {
    background-color: #2980b9;
    border-color: #2980b9;
}

/* Pagination */
.pagination-nav {
    display: flex;
    justify-content: center;
    gap: 0.5rem;
    margin-top: 2rem;
}

.pagination-nav a {
    padding: 8px 16px;
    border: 1px solid #ddd;
    border-radius: 4px;
    text-decoration: none;
    color: #3498db;
}

.pagination-nav a:hover {
    background: #3498db;
    color: white;
}

.pagination-nav .current {
    padding: 8px 16px;
    background: #3498db;
    color: white;
    border-radius: 4px;
}
```

### Custom JavaScript

**`core/static/core/js/main.js`:**
```javascript
// ===== Main JavaScript =====

document.addEventListener('DOMContentLoaded', function() {

    // Auto-dismiss alerts after 5 seconds
    const alerts = document.querySelectorAll('.alert-dismissible');
    alerts.forEach(function(alert) {
        setTimeout(function() {
            const closeBtn = alert.querySelector('.btn-close');
            if (closeBtn) closeBtn.click();
        }, 5000);
    });

    // Confirm delete actions
    const deleteForms = document.querySelectorAll('.delete-form');
    deleteForms.forEach(function(form) {
        form.addEventListener('submit', function(e) {
            if (!confirm('Are you sure you want to delete this?')) {
                e.preventDefault();
            }
        });
    });

    // Character counter for textareas
    const textareas = document.querySelectorAll('textarea[maxlength]');
    textareas.forEach(function(textarea) {
        const maxLen = textarea.getAttribute('maxlength');
        const counter = document.createElement('small');
        counter.className = 'text-muted';
        counter.textContent = `0 / ${maxLen}`;
        textarea.parentNode.appendChild(counter);

        textarea.addEventListener('input', function() {
            counter.textContent = `${this.value.length} / ${maxLen}`;
        });
    });
});
```

### Collect Static Files for Production

```bash
# Gather all static files into STATIC_ROOT
python manage.py collectstatic

# This creates the staticfiles/ directory with all static assets
```

---

## 📅 Day 5: Database Query Optimization

### The N+1 Problem

```python
# BAD — N+1 queries (1 for posts + 1 per post for author)
posts = Post.objects.all()
for post in posts:
    print(post.author.username)  # Each access triggers a query!

# GOOD — select_related for ForeignKey (JOIN)
posts = Post.objects.select_related('author', 'category').all()
for post in posts:
    print(post.author.username)  # No extra queries!

# GOOD — prefetch_related for ManyToMany and reverse FK
posts = Post.objects.prefetch_related('tags', 'comments').all()
for post in posts:
    print(post.tags.all())  # Pre-loaded, no extra queries!
```

### Combine Both

```python
# Optimal query for post list
posts = Post.objects.select_related(
    'author', 'category'
).prefetch_related(
    'tags', 'comments'
).order_by('-created_at')
```

### Django Debug Toolbar

Install it to see queries in real-time:

```bash
pip install django-debug-toolbar
```

**`myproject/settings.py`:**
```python
INSTALLED_APPS = [
    # ...
    'debug_toolbar',
]

MIDDLEWARE = [
    'debug_toolbar.middleware.DebugToolbarMiddleware',
    # ... other middleware
]

INTERNAL_IPS = ['127.0.0.1']
```

**`myproject/urls.py`:**
```python
from django.conf import settings

if settings.DEBUG:
    import debug_toolbar
    urlpatterns = [
        path('__debug__/', include(debug_toolbar.urls)),
    ] + urlpatterns
```

### Query Optimization Tips

```python
# 1. Use .only() to load specific fields
posts = Post.objects.only('title', 'created_at')

# 2. Use .defer() to exclude heavy fields
posts = Post.objects.defer('content')  # Skip large text field

# 3. Use .values() or .values_list() for dictionaries/tuples
titles = Post.objects.values_list('title', flat=True)

# 4. Use .count() instead of len()
count = Post.objects.count()  # SQL COUNT()
# NOT: count = len(Post.objects.all())  # Loads ALL objects!

# 5. Use .exists() instead of bool()
has_posts = Post.objects.filter(author=user).exists()  # SQL EXISTS
# NOT: has_posts = bool(Post.objects.filter(author=user))

# 6. Use .bulk_create() for mass inserts
posts = [Post(title=f'Post {i}', content='...', author=user, category=cat)
         for i in range(100)]
Post.objects.bulk_create(posts)

# 7. Use .update() for mass updates
Post.objects.filter(category=old_cat).update(category=new_cat)

# 8. Use F() expressions for field-level operations
from django.db.models import F
Post.objects.filter(pk=1).update(view_count=F('view_count') + 1)
```

---

## 📅 Day 6: Caching

### Basic Caching Setup

```python
# myproject/settings.py

# Development: In-memory cache
CACHES = {
    'default': {
        'BACKEND': 'django.core.cache.backends.locmem.LocMemCache',
    }
}

# Production: Redis (recommended)
# pip install django-redis
# CACHES = {
#     'default': {
#         'BACKEND': 'django.core.cache.backends.redis.RedisCache',
#         'LOCATION': 'redis://127.0.0.1:6379/1',
#     }
# }
```

### View-Level Caching

```python
from django.views.decorators.cache import cache_page

# Cache the entire view for 15 minutes
@cache_page(60 * 15)
def post_list(request):
    posts = Post.objects.all()
    return render(request, 'core/post_list.html', {'posts': posts})
```

### Template Fragment Caching

```html
{% load cache %}

{% cache 300 sidebar %}
    <!-- This block is cached for 5 minutes -->
    <div class="sidebar">
        <h3>Categories</h3>
        {% for cat in categories %}
            <a href="{% url 'core:category' cat.slug %}">{{ cat.name }}</a>
        {% endfor %}
    </div>
{% endcache %}

{% cache 300 post_list user.id %}
    <!-- Cache per user (different cache for each user) -->
    {% for post in posts %}
        <div class="post-card">{{ post.title }}</div>
    {% endfor %}
{% endcache %}
```

### Low-Level Cache API

```python
from django.core.cache import cache

# Set a cache key
cache.set('popular_posts', popular_posts, timeout=600)  # 10 minutes

# Get from cache
popular = cache.get('popular_posts')
if popular is None:
    popular = Post.objects.order_by('-view_count')[:5]
    cache.set('popular_posts', popular, timeout=600)

# Delete a cache key
cache.delete('popular_posts')

# get_or_set — atomic get/set
popular = cache.get_or_set(
    'popular_posts',
    Post.objects.order_by('-view_count')[:5],
    timeout=600
)
```

---

## 📅 Day 7: Test Coverage & Best Practices

### Install Coverage Tool

```bash
pip install coverage
```

### Run Tests with Coverage

```bash
# Run tests and measure coverage
coverage run manage.py test

# View coverage report in terminal
coverage report

# Generate HTML report
coverage html
# Open htmlcov/index.html in your browser
```

### Coverage Configuration

```ini
# .coveragerc (create in project root)
[run]
source = core
omit =
    */migrations/*
    */tests/*
    */__init__.py

[report]
show_missing = True
fail_under = 80
```

### Testing Best Practices

```python
# 1. Use setUp() for shared test data
class PostTest(TestCase):
    def setUp(self):
        self.user = User.objects.create_user('test', password='pass')

# 2. Use setUpTestData() for read-only data (faster)
class PostTest(TestCase):
    @classmethod
    def setUpTestData(cls):
        cls.user = User.objects.create_user('test', password='pass')

# 3. Test each behavior independently
def test_post_title_max_length(self):
    ...

def test_post_requires_author(self):
    ...

# 4. Use descriptive test names
def test_unauthenticated_user_cannot_create_post(self):
    ...

# 5. Test both success and failure paths
def test_valid_form_creates_post(self):
    ...

def test_empty_title_shows_error(self):
    ...
```

---

## ✅ Week 6 Checklist

- [ ] Wrote tests for at least one model
- [ ] Wrote tests for at least one view (GET & POST)
- [ ] Wrote tests for at least one form (valid & invalid)
- [ ] All tests pass with `python manage.py test`
- [ ] Set up static files directory structure
- [ ] Created a `base.html` with Bootstrap
- [ ] Added custom CSS styling for posts
- [ ] Used `{% static %}` tag in templates
- [ ] Ran `collectstatic` and understand its purpose
- [ ] Used `select_related` and `prefetch_related` in views
- [ ] Installed Django Debug Toolbar
- [ ] Implemented at least one form of caching
- [ ] Ran coverage report and reviewed results

---

## 🏆 Week 6 Challenges

1. **100% Model Coverage**: Write tests to achieve 100% coverage on all models
2. **API Testing**: Write tests for your REST API endpoints from Week 5
3. **Dark Mode**: Add a CSS dark mode toggle using JavaScript and `localStorage`
4. **Query Audit**: Use Debug Toolbar to find and fix all N+1 queries in your views
5. **Cache Strategy**: Implement a cache invalidation strategy — clear post cache when a new post is created

---

## 📚 Resources

- [Django Testing Documentation](https://docs.djangoproject.com/en/stable/topics/testing/)
- [Django Static Files Guide](https://docs.djangoproject.com/en/stable/howto/static-files/)
- [Django Debug Toolbar](https://django-debug-toolbar.readthedocs.io/)
- [Django Caching](https://docs.djangoproject.com/en/stable/topics/cache/)
- [Bootstrap 5 Documentation](https://getbootstrap.com/docs/5.3/)
- [Coverage.py Documentation](https://coverage.readthedocs.io/)
