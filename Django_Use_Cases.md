# 🎓 Django Use Cases: Complete Examples & Documentation

A practical guide with working code examples for every Django concept mentioned in the tutorial.

---

## 📁 **Root Level Use Cases**

### 1. **`manage.py` Commands**

#### ✅ Run Development Server
**Command:**
```bash
python manage.py runserver
```
**What it does:** Starts Django's built-in development server at `http://127.0.0.1:8000/`

**Variations:**
```bash
# Custom port
python manage.py runserver 8080

# Allow network access (for mobile dev, Docker, etc.)
python manage.py runserver 0.0.0.0:8000

# With autoreload disabled (faster for some setups)
python manage.py runserver --noreload
```

---

#### ✅ Create Migrations
**Command:**
```bash
python manage.py makemigrations
```
**What it does:** Detects changes in models and creates migration files

**Example Workflow:**
```python
# 1. Edit models.py
class Post(models.Model):
    title = models.CharField(max_length=200)

# 2. Run makemigrations
$ python manage.py makemigrations
Migrations for 'core':
  core/migrations/0001_initial.py
    - Create model Post

# 3. Check what will change
$ python manage.py sqlmigrate core 0001
```

**With specific app:**
```bash
python manage.py makemigrations core
python manage.py makemigrations blog users
```

---

#### ✅ Apply Migrations
**Command:**
```bash
python manage.py migrate
```
**What it does:** Applies pending migrations to the database

**Example Output:**
```
Operations to perform:
  Apply all migrations: admin, auth, core, sessions
Running migrations:
  Applying core.0001_initial... OK
```

**Unapply a migration:**
```bash
python manage.py migrate core 0001
# Goes back to migration 0001
```

---

#### ✅ Create Admin User
**Command:**
```bash
python manage.py createsuperuser
```
**Interactive Prompt:**
```
Username (leave blank to create no admin users): admin
Email address: admin@example.com
Password: ********
Password (again): ********
Superuser created successfully.
```

**Non-interactive (for scripts):**
```bash
echo "admin|admin@example.com|password123" | python manage.py createsuperuser --noinput
```

---

#### ✅ Start New App
**Command:**
```bash
python manage.py startapp blog
```
**Creates:**
```
blog/
├── __init__.py
├── admin.py
├── apps.py
├── models.py
├── tests.py
└── views.py
```

**Next Steps:**
1. Add `'blog'` to `INSTALLED_APPS` in `settings.py`
2. Create models in `blog/models.py`
3. Register in `blog/admin.py`

---

#### ✅ Run Tests
**Command:**
```bash
python manage.py test
```
**Example Test File (`core/tests.py`):**
```python
from django.test import TestCase
from django.urls import reverse
from .models import Post

class PostTests(TestCase):
    def setUp(self):
        Post.objects.create(title="Test Post", content="Content")
    
    def test_post_creation(self):
        post = Post.objects.get(title="Test Post")
        self.assertEqual(post.title, "Test Post")
    
    def test_home_view(self):
        response = self.client.get(reverse('home'))
        self.assertEqual(response.status_code, 200)
```

**Run specific tests:**
```bash
python manage.py test core
python manage.py test core.tests.PostTests
python manage.py test core.tests.PostTests.test_post_creation
```

**With verbosity:**
```bash
python manage.py test -v 2  # Detailed output
python manage.py test --keepdb  # Keep test database
```

---

#### ✅ Start Django Shell
**Command:**
```bash
python manage.py shell
```
**Interactive Examples:**
```python
# Import models
from core.models import Post

# Create objects
post = Post.objects.create(title="Hello", content="World")

# Query database
posts = Post.objects.all()
print(posts.count())

# Update objects
post.title = "Updated"
post.save()

# Delete objects
post.delete()

# Exit with Ctrl+D or exit()
```

**Plus shell (auto-imports all models):**
```bash
python manage.py shell_plus
```

---

### 2. **`requirements.txt` Use Cases**

#### ✅ Share Project with Teammates
**Generate requirements:**
```bash
pip freeze > requirements.txt
```

**Install on another machine:**
```bash
pip install -r requirements.txt
```

**Example `requirements.txt`:**
```
Django==6.0.3
Pillow==11.0.0
djangorestframework==3.15.2
psycopg2-binary==2.9.9
gunicorn==22.0.0
```

---

#### ✅ Deploy to Production
**Create separate requirements:**
```bash
# Development
pip freeze > requirements-dev.txt

# Production (exclude dev packages)
pip freeze > requirements.txt
```

**Install in production:**
```bash
# On server
pip install -r requirements.txt --no-cache-dir
```

---

#### ✅ Recreate Environment
**Delete and recreate venv:**
```bash
# Remove old venv
rm -rf venv/

# Create new one
python -m venv venv
source venv/bin/activate

# Install dependencies
pip install -r requirements.txt
```

---

### 3. **`db.sqlite3` Use Cases**

#### ✅ Learn SQL with DB Browser
**Download:** [DB Browser for SQLite](https://sqlitebrowser.org/)

**Steps:**
1. Open `db.sqlite3` in DB Browser
2. Browse tables: `auth_user`, `core_post`, `django_content_type`
3. Run SQL queries:
```sql
SELECT * FROM core_post;
SELECT title FROM core_post WHERE id > 5;
```

---

#### ✅ Understand ORM → SQL
**Enable SQL logging in `settings.py`:**
```python
LOGGING = {
    'version': 1,
    'handlers': {'console': {'class': 'logging.StreamHandler'}},
    'loggers': {
        'django.db.backends': {
            'handlers': ['console'],
            'level': 'DEBUG',
        },
    },
}
```

**Now see SQL in terminal:**
```python
# In Django shell
Post.objects.all()
# Output: SELECT "core_post"."id", ... FROM "core_post"
```

---

#### ✅ Backup/Restore
**Backup:**
```bash
cp db.sqlite3 db_backup_$(date +%Y%m%d).sqlite3
```

**Restore:**
```bash
# Stop server
cp db_backup_20240101.sqlite3 db.sqlite3

# Reapply migrations if needed
python manage.py migrate
```

---

### 4. **`venv/` Use Cases**

#### ✅ Avoid Dependency Conflicts
**Project A (Django 4.2):**
```bash
python3 -m venv venv_django4
source venv_django/bin/activate
pip install Django==4.2
```

**Project B (Django 6.0):**
```bash
python3 -m venv venv_django6
source venv_django6/bin/activate
pip install Django==6.0
```

---

#### ✅ Test Different Versions
```bash
# Test Django 5.0
pip install Django==5.0
python manage.py test

# Revert to 6.0
pip install Django==6.0
```

---

## 📁 **`myproject/` Folder Use Cases**

### 5. **`settings.py` Use Cases**

#### ✅ Enable/Disable Apps
**In `settings.py`:**
```python
INSTALLED_APPS = [
    'django.contrib.admin',
    # 'django.contrib.auth',  # Commented out - disabled
    'django.contrib.contenttypes',
    'core',
    # 'debug_toolbar',  # Uncomment to enable
]
```

**Effect:** Disabled apps won't load their views, models, or URLs.

---

#### ✅ Change Database Backend
**SQLite (default):**
```python
DATABASES = {
    'default': {
        'ENGINE': 'django.db.backends.sqlite3',
        'NAME': BASE_DIR / 'db.sqlite3',
    }
}
```

**PostgreSQL:**
```python
DATABASES = {
    'default': {
        'ENGINE': 'django.db.backends.postgresql',
        'NAME': 'mydatabase',
        'USER': 'myuser',
        'PASSWORD': 'mypassword',
        'HOST': 'localhost',
        'PORT': '5432',
    }
}
```

**Install PostgreSQL adapter:**
```bash
pip install psycopg2-binary
```

---

#### ✅ Add Custom Middleware
**Create `myproject/middleware.py`:**
```python
from django.utils.deprecation import MiddlewareMixin

class LoggingMiddleware(MiddlewareMixin):
    def process_request(self, request):
        print(f"Request: {request.method} {request.path}")
        return None
```

**Add to `settings.py`:**
```python
MIDDLEWARE = [
    'django.middleware.security.SecurityMiddleware',
    'myproject.middleware.LoggingMiddleware',  # Added
    'django.contrib.sessions.middleware.SessionMiddleware',
    # ... rest of middleware
]
```

---

#### ✅ Configure Email Settings
**For Gmail:**
```python
EMAIL_BACKEND = 'django.core.mail.backends.smtp.EmailBackend'
EMAIL_HOST = 'smtp.gmail.com'
EMAIL_PORT = 587
EMAIL_USE_TLS = True
EMAIL_HOST_USER = 'your-email@gmail.com'
EMAIL_HOST_PASSWORD = 'your-app-password'  # Not actual password!
DEFAULT_FROM_EMAIL = 'your-email@gmail.com'
```

**Send email in view:**
```python
from django.core.mail import send_mail

def contact_view(request):
    send_mail(
        'Subject here',
        'Message here',
        'from@example.com',
        ['to@example.com'],
        fail_silently=False,
    )
```

---

#### ✅ Set Up Internationalization (i18n)
**In `settings.py`:**
```python
LANGUAGE_CODE = 'en-us'
USE_I18N = True
LANGUAGES = [
    ('en', 'English'),
    ('es', 'Spanish'),
    ('fr', 'French'),
]
LOCALE_PATHS = [
    BASE_DIR / 'locale',
]
```

**In templates:**
```html
{% load i18n %}
{% trans "Hello" %}
```

**Create translations:**
```bash
python manage.py makemessages -l es
python manage.py compilemessages
```

---

### 6. **`urls.py` Use Cases**

#### ✅ Add New Routes
**In `core/views.py`:**
```python
def contact(request):
    return render(request, 'core/contact.html')
```

**In `core/urls.py`:**
```python
from . import views

urlpatterns = [
    path('', views.home, name='home'),
    path('about/', views.about, name='about'),
    path('contact/', views.contact, name='contact'),  # Added
]
```

**Access:** `http://127.0.0.1:8000/contact/`

---

#### ✅ Use Regex Patterns
**In `core/urls.py`:**
```python
from django.urls import path, re_path

# Named groups
re_path(r'^blog/(?P<year>\d{4})/(?P<month>\d{2})/$', views.blog_archive),

# Or with path (Django 2.0+)
path('blog/<int:year>/<int:month>/', views.blog_archive),
```

**In `core/views.py`:**
```python
def blog_archive(request, year, month):
    print(f"Year: {year}, Month: {month}")
    return HttpResponse(f"Archive for {year}-{month}")
```

---

#### ✅ Name URLs for Reverse Lookups
**In `core/urls.py`:**
```python
urlpatterns = [
    path('post/<int:pk>/', views.post_detail, name='post_detail'),
]
```

**In templates:**
```html
<a href="{% url 'post_detail' post.pk %}">Read More</a>
```

**In Python:**
```python
from django.urls import reverse

url = reverse('post_detail', kwargs={'pk': 1})
# Returns: '/post/1/'
```

---

#### ✅ Include App URLs
**Create `blog/urls.py`:**
```python
from django.urls import path
from . import views

app_name = 'blog'  # Namespace

urlpatterns = [
    path('', views.blog_home, name='home'),
    path('post/<int:pk>/', views.post_detail, names='detail'),
]
```

**In `myproject/urls.py`:**
```python
from django.urls import path, include

urlpatterns = [
    path('admin/', admin.site.urls),
    path('', include('core.urls')),
    path('blog/', include('blog.urls')),  # Added
]
```

**Access:** `http://127.0.0.1:8000/blog/post/1/`

---

#### ✅ Add URL Parameters
**In `core/urls.py`:**
```python
urlpatterns = [
    # Integer parameter
    path('user/<int:user_id>/', views.user_profile),
    
    # String parameter
    path('product/<slug:slug>/', views.product_detail),
    
    # Path parameter (includes slashes)
    path('files/<path:file_path>/', views.file_view),
    
    # Multiple parameters
    path('shop/<category>/<subcategory>/', views.shop_view),
]
```

**In `core/views.py`:**
```python
def user_profile(request, user_id):
    user = User.objects.get(pk=user_id)
    return render(request, 'core/profile.html', {'user': user})

def product_detail(request, slug):
    product = Product.objects.get(slug=slug)
    return render(request, 'core/product.html', {'product': product})
```

---

### 7. **`wsgi.py` Use Cases**

#### ✅ Deploy with Gunicorn
**Install Gunicorn:**
```bash
pip install gunicorn
```

**Run production server:**
```bash
gunicorn myproject.wsgi:application --bind 0.0.0.0:8000
```

**With multiple workers:**
```bash
gunicorn myproject.wsgi:application --bind 0.0.0.0:8000 --workers 4
```

**With Nginx (nginx.conf):**
```nginx
server {
    listen 80;
    server_name example.com;
    
    location / {
        proxy_pass http://127.0.0.1:8000;
        proxy_set_header Host $host;
        proxy_set_header X-Real-IP $remote_addr;
    }
    
    location /static/ {
        alias /path/to/static/;
    }
}
```

---

#### ✅ Configure for Heroku
**Create `Procfile`:**
```
web: gunicorn myproject.wsgi:application
```

**Set config vars:**
```bash
heroku config:set SECRET_KEY='your-secret-key'
heroku config:set DEBUG='False'
```

**Deploy:**
```bash
git push heroku main
```

---

### 8. **`asgi.py` Use Cases**

#### ✅ Build Real-Time Chat
**Install Channels:**
```bash
pip install django-channels daphne
```

**In `settings.py`:**
```python
ASGI_APPLICATION = 'myproject.asgi.application'

CHANNEL_LAYERS = {
    'default': {
        'BACKEND': 'channels.layers.InMemoryChannelLayer'
    }
}
```

**Create consumer (`core/consumers.py`):**
```python
import json
from channels.generic.websocket import AsyncWebsocketConsumer

class ChatConsumer(AsyncWebsocketConsumer):
    async def connect(self):
        await self.accept()
        await self.channel_layer.group_add('chat', self.channel_name)
    
    async def disconnect(self, close_code):
        await self.channel_layer.group_discard('chat', self.channel_name)
    
    async def receive(self, text_data):
        data = json.loads(text_data)
        message = data['message']
        
        await self.channel_layer.group_send(
            'chat',
            {'type': 'chat_message', 'message': message}
        )
    
    async def chat_message(self, event):
        await self.send(text_data=json.dumps({'message': event['message']}))
```

**Add to `asgi.py`:**
```python
from channels.routing import ProtocolTypeRouter, URLRouter
from django.core.asgi import get_asgi_application
import core.routing

django_asgi_app = get_asgi_application()

application = ProtocolTypeRouter({
    'http': django_asgi_app,
    'websocket': URLRouter(core.routing.websocket_urlpatterns),
})
```

---

## 📁 **`core/` Folder Use Cases**

### 9. **`views.py` Use Cases**

#### ✅ Function-Based Views (FBVs)
**Simple view:**
```python
from django.http import HttpResponse

def hello(request):
    return HttpResponse("Hello, World!")
```

**With template:**
```python
from django.shortcuts import render

def home(request):
    context = {
        'title': 'Home Page',
        'posts': Post.objects.all(),
    }
    return render(request, 'core/home.html', context)
```

---

#### ✅ Class-Based Views (CBVs)
**ListView example:**
```python
from django.views.generic import ListView
from .models import Post

class PostListView(ListView):
    model = Post
    template_name = 'core/post_list.html'
    context_object_name = 'posts'
    paginate_by = 10
```

**DetailView example:**
```python
from django.views.generic import DetailView

class PostDetailView(DetailView):
    model = Post
    template_name = 'core/post_detail.html'
    context_object_name = 'post'
```

**CreateView example:**
```python
from django.views.generic import CreateView
from django.urls import reverse_lazy

class PostCreateView(CreateView):
    model = Post
    fields = ['title', 'content']
    template_name = 'core/post_form.html'
    success_url = reverse_lazy('post_list')
```

---

#### ✅ API Views with JsonResponse
**Return JSON:**
```python
from django.http import JsonResponse
from .models import Post

def post_api(request):
    posts = Post.objects.all()
    data = [
        {'id': post.id, 'title': post.title}
        for post in posts
    ]
    return JsonResponse(data, safe=False)
```

**With DRF (Django REST Framework):**
```python
from rest_framework.decorators import api_view
from rest_framework.response import Response

@api_view(['GET'])
def post_list(request):
    posts = Post.objects.all()
    serializer = PostSerializer(posts, many=True)
    return Response(serializer.data)
```

---

#### ✅ Form Handling
**GET request (show form):**
```python
from django.shortcuts import render
from .forms import ContactForm

def contact(request):
    if request.method == 'POST':
        form = ContactForm(request.POST)
        if form.is_valid():
            # Process form
            name = form.cleaned_data['name']
            email = form.cleaned_data['email']
            message = form.cleaned_data['message']
            
            # Send email, save to DB, etc.
            return redirect('contact_success')
    else:
        form = ContactForm()
    
    return render(request, 'core/contact.html', {'form': form})
```

---

#### ✅ Authentication Checks
**Login required:**
```python
from django.contrib.auth.decorators import login_required

@login_required
def dashboard(request):
    return render(request, 'core/dashboard.html')
```

**Custom check:**
```python
from django.contrib.auth.decorators import user_passes_test

def is_staff(user):
    return user.is_staff

@user_passes_test(is_staff)
def admin_only(request):
    return render(request, 'core/admin.html')
```

**In class-based views:**
```python
from django.contrib.auth.mixins import LoginRequiredMixin

class DashboardView(LoginRequiredMixin, View):
    login_url = '/login/'
    redirect_field_name = 'redirect_to'
    
    def get(self, request):
        return render(request, 'core/dashboard.html')
```

---

#### ✅ Redirects
**Named URL redirect:**
```python
from django.shortcuts import redirect

def create_post(request):
    # ... create post ...
    return redirect('post_detail', pk=post.id)
```

**External redirect:**
```python
return redirect('https://www.google.com')
```

**HTTP 301 (permanent):**
```python
return redirect('old_url', permanent=True)
```

---

#### ✅ File Uploads
**Model:**
```python
class Document(models.Model):
    uploaded_file = models.FileField()
```

**View:**
```python
def upload_file(request):
    if request.method == 'POST' and request.FILES['uploaded_file']:
        uploaded_file = request.FILES['uploaded_file']
        document = Document(uploaded_file=uploaded_file)
        document.save()
        return redirect('upload_success')
    
    return render(request, 'core/upload.html')
```

**Settings:**
```python
MEDIA_URL = '/media/'
MEDIA_ROOT = BASE_DIR / 'media'
```

**URLs (development only):**
```python
from django.conf import settings
from django.conf.urls.static import static

urlpatterns = [
    # ... your urls
]

if settings.DEBUG:
    urlpatterns += static(settings.MEDIA_URL, 
                         document_root=settings.MEDIA_ROOT)
```

---

### 10. **`urls.py` (App) Use Cases**

#### ✅ Organize URLs by Feature
**`blog/urls.py`:**
```python
from django.urls import path
from . import views

app_name = 'blog'

urlpatterns = [
    path('', views.blog_home, name='home'),
    path('about/', views.blog_about, name='about'),
    path('post/<int:pk>/', views.post_detail, name='detail'),
    path('post/<int:pk>/edit/', views.post_edit, name='edit'),
    path('post/<int:pk>/delete/', views.post_delete, name='delete'),
]
```

---

#### ✅ URL Reversing in Templates
**In template:**
```html
<!-- Named URL -->
<a href="{% url 'post_detail' post.pk %}">View Post</a>

<!-- With app namespace -->
<a href="{% url 'blog:post_detail' post.pk %}">View Post</a>

<!-- With arguments -->
<a href="{% url 'user_profile' user.username %}">Profile</a>
```

---

#### ✅ URL Parameters
**Capture groups:**
```python
# Integer
path('post/<int:pk>/', views.post_detail)

# String (alphanumeric + underscore)
path('user/<str:username>/', views.user_profile)

# Slug (URL-friendly string)
path('article/<slug:slug>/', views.article_detail)

# UUID
path('item/<uuid:item_id>/', views.item_detail)

# Path (includes slashes)
path('files/<path:file_path>/', views.file_view)
```

---

#### ✅ Group URLs with app_name
**In `blog/urls.py`:**
```python
app_name = 'blog'

urlpatterns = [
    path('', views.home, name='home'),
]
```

**Reference in other files:**
```python
# In views
from django.urls import reverse
url = reverse('blog:home')

# In templates
<a href="{% url 'blog:home' %}">Blog Home</a>
```

---

### 11. **`models.py` Use Cases**

#### ✅ Create a Post Model
```python
from django.db import models
from django.contrib.auth.models import User
from django.urls import reverse
from django.utils.text import slugify

class Post(models.Model):
    title = models.CharField(max_length=200)
    slug = models.SlugField(unique=True, blank=True)
    content = models.TextField()
    author = models.ForeignKey(User, on_delete=models.CASCADE)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)
    published = models.BooleanField(default=False)
    
    class Meta:
        ordering = ['-created_at']
        indexes = [
            models.Index(fields=['-created_at']),
        ]
    
    def __str__(self):
        return self.title
    
    def save(self, *args, **kwargs):
        if not self.slug:
            self.slug = slugify(self.title)
        super().save(*args, **kwargs)
    
    def get_absolute_url(self):
        return reverse('post_detail', kwargs={'pk': self.pk})
    
    def published_posts(self):
        return Post.objects.filter(published=True)
```

---

#### ✅ ForeignKey Relationships
**One-to-Many:**
```python
class Author(models.Model):
    name = models.CharField(max_length=100)

class Book(models.Model):
    title = models.CharField(max_length=200)
    author = models.ForeignKey(Author, on_delete=models.CASCADE)
```

**Access:**
```python
# Get author of a book
book.author.name

# Get all books by an author
author.book_set.all()

# With related_name
class Book(models.Model):
    author = models.ForeignKey(Author, on_delete=models.CASCADE, related_name='books')

author.books.all()  # Cleaner!
```

---

#### ✅ ManyToManyField
```python
class Post(models.Model):
    title = models.CharField(max_length=200)
    tags = models.ManyToManyField('Tag', blank=True)

class Tag(models.Model):
    name = models.CharField(max_length=50)
```

**Usage:**
```python
# Create post with tags
post = Post.objects.create(title="My Post")
post.tags.add(tag1, tag2)

# Get all posts with a tag
Tag.objects.get(name='Django').post_set.all()

# Filter by tags
Post.objects.filter(tags__name='Django')
```

---

#### ✅ Model Methods
```python
class Product(models.Model):
    name = models.CharField(max_length=100)
    price = models.DecimalField(max_digits=10, decimal_places=2)
    tax_rate = models.DecimalField(max_digits=5, decimal_places=2, default=0.10)
    
    def get_price_with_tax(self):
        return self.price * (1 + self.tax_rate)
    
    def is_expensive(self):
        return self.price > 100
    
    @classmethod
    def get_expensive_products(cls):
        return cls.objects.filter(price__gt=100)
    
    @staticmethod
    def calculate_discount(price, percentage):
        return price * (1 - percentage / 100)
```

**Usage:**
```python
product = Product.objects.first()
product.get_price_with_tax()  # Instance method
Product.get_expensive_products()  # Class method
Product.calculate_discount(100, 20)  # Static method
```

---

#### ✅ Define __str__
```python
class User(models.Model):
    username = models.CharField(max_length=150)
    email = models.EmailField()
    
    def __str__(self):
        return f"{self.username} ({self.email})"
```

**Why it matters:**
- Shows in Django admin
- Shows in Django shell: `print(user)`
- Shows in template: `{{ user }}`

---

#### ✅ Run makemigrations
**After changing models:**
```bash
# Detect changes
python manage.py makemigrations

# See what will change
python manage.py sqlmigrate core 0002

# Apply changes
python manage.py migrate

# Fake a migration (already applied)
python manage.py migrate --fake core 0002
```

---

### 12. **`apps.py` Use Cases**

#### ✅ Connect Signals in ready()
```python
from django.apps import AppConfig

class CoreConfig(AppConfig):
    default_auto_field = 'django.db.models.BigAutoField'
    name = 'core'
    
    def ready(self):
        import core.signals  # Import signals
```

**Create `core/signals.py`:**
```python
from django.db.models.signals import post_save
from django.dispatch import receiver
from .models import Post

@receiver(post_save, sender=Post)
def create_post_slug(sender, instance, created, **kwargs):
    if created:
        instance.slug = slugify(instance.title)
        instance.save()
```

---

#### ✅ Customize App Behavior
```python
class CoreConfig(AppConfig):
    name = 'core'
    verbose_name = "Core Application"
    
    def ready(self):
        # Register custom admin actions
        from . import admin
```

---

### 13. **`admin.py` Use Cases**

#### ✅ Register Models
```python
from django.contrib import admin
from .models import Post

@admin.register(Post)
class PostAdmin(admin.ModelAdmin):
    pass
```

**Or:**
```python
admin.site.register(Post)
```

---

#### ✅ Customize List Display
```python
@admin.register(Post)
class PostAdmin(admin.ModelAdmin):
    list_display = ['title', 'author', 'created_at', 'published']
    list_display_links = ['title', 'author']
    list_filter = ['published', 'created_at']
    search_fields = ['title', 'content']
    date_hierarchy = 'created_at'
    list_per_page = 25
    list_editable = ['published']
    ordering = ['-created_at']
```

---

#### ✅ Add Search
```python
class PostAdmin(admin.ModelAdmin):
    search_fields = ['title', 'content', 'author__username']
    search_help_text = "Search by title, content, or author username"
```

---

#### ✅ Custom Admin Actions
```python
from django.contrib import admin
from django.core.mail import mail_managers

@admin.register(Post)
class PostAdmin(admin.ModelAdmin):
    actions = ['make_published', 'send_notification']
    
    def make_published(self, request, queryset):
        updated = queryset.update(published=True)
        self.message_user(request, f'{updated} posts were published.')
    
    make_published.short_description = "Publish selected posts"
    
    def send_notification(self, request, queryset):
        count = queryset.count()
        mail_managers(
            subject=f'{count} new posts',
            message=f'You have {count} new posts to review.'
        )
        self.message_user(request, 'Notification sent.')
    
    send_notification.short_description = "Send notification"
```

---

### 14. **`tests.py` Use Cases**

#### ✅ Test Views
```python
from django.test import TestCase
from django.urls import reverse
from django.contrib.auth import get_user_model
from .models import Post

User = get_user_model()

class PostViewTests(TestCase):
    def setUp(self):
        self.user = User.objects.create_user(username='testuser', password='testpass')
        self.post = Post.objects.create(
            title='Test Post',
            content='Test Content',
            author=self.user
        )
    
    def test_home_view_status_code(self):
        response = self.client.get(reverse('home'))
        self.assertEqual(response.status_code, 200)
    
    def test_post_detail_view(self):
        response = self.client.get(reverse('post_detail', kwargs={'pk': self.post.pk}))
        self.assertEqual(response.status_code, 200)
        self.assertContains(response, 'Test Post')
    
    def test_login_required(self):
        response = self.client.get(reverse('post_create'))
        self.assertRedirects(response, f'/login/?next={reverse("post_create")}')
```

---

#### ✅ Test Models
```python
class PostModelTests(TestCase):
    def test_str_method(self):
        post = Post.objects.create(title='Test', content='Content', author=self.user)
        self.assertEqual(str(post), 'Test')
    
    def test_get_absolute_url(self):
        post = Post.objects.create(title='Test', content='Content', author=self.user)
        self.assertEqual(post.get_absolute_url(), f'/post/{post.pk}/')
    
    def test_slug_generation(self):
        post = Post.objects.create(title='Hello World!', content='Content', author=self.user)
        self.assertEqual(post.slug, 'hello-world')
```

---

#### ✅ Test Forms
```python
from .forms import ContactForm

class ContactFormTests(TestCase):
    def test_valid_form(self):
        form = ContactForm({
            'name': 'John',
            'email': 'john@example.com',
            'message': 'Hello'
        })
        self.assertTrue(form.is_valid())
    
    def test_invalid_email(self):
        form = ContactForm({
            'name': 'John',
            'email': 'invalid-email',
            'message': 'Hello'
        })
        self.assertFalse(form.is_valid())
        self.assertIn('email', form.errors)
```

---

#### ✅ Use TestCase
```python
from django.test import TestCase, Client
from django.contrib.auth.models import User

class IntegrationTests(TestCase):
    def setUp(self):
        self.client = Client()
        self.user = User.objects.create_user(username='test', password='pass')
    
    def test_login_flow(self):
        # Login
        response = self.client.post('/login/', {
            'username': 'test',
            'password': 'pass'
        })
        self.assertRedirects(response, '/dashboard/')
        
        # Access protected page
        response = self.client.get('/dashboard/')
        self.assertEqual(response.status_code, 200)
```

---

### 15. **`forms.py` Use Cases**

#### ✅ Create Contact Form
```python
from django import forms

class ContactForm(forms.Form):
    name = forms.CharField(
        max_length=100,
        widget=forms.TextInput(attrs={'class': 'form-control', 'placeholder': 'Your Name'})
    )
    email = forms.EmailField(
        widget=forms.EmailInput(attrs={'class': 'form-control', 'placeholder': 'Your Email'})
    )
    subject = forms.CharField(
        max_length=200,
        widget=forms.TextInput(attrs={'class': 'form-control', 'placeholder': 'Subject'})
    )
    message = forms.CharField(
        widget=forms.Textarea(attrs={'class': 'form-control', 'rows': 5, 'placeholder': 'Your Message'})
    )
    
    def clean_email(self):
        email = self.cleaned_data.get('email')
        if 'banned.com' in email:
            raise forms.ValidationError('This email domain is not allowed.')
        return email
```

---

#### ✅ User Registration Form
```python
from django import forms
from django.contrib.auth.models import User
from django.contrib.auth.forms import UserCreationForm

class UserRegistrationForm(UserCreationForm):
    email = forms.EmailField(required=True)
    
    class Meta:
        model = User
        fields = ['username', 'email', 'password1', 'password2']
    
    def clean_email(self):
        email = self.cleaned_data.get('email')
        if User.objects.filter(email=email).exists():
            raise forms.ValidationError('Email already registered.')
        return email
```

---

#### ✅ ModelForm
```python
from django import forms
from .models import Post

class PostForm(forms.ModelForm):
    class Meta:
        model = Post
        fields = ['title', 'content', 'published']
        widgets = {
            'content': forms.Textarea(attrs={'rows': 10}),
            'published': forms.CheckboxInput(),
        }
        labels = {
            'title': 'Post Title',
            'content': 'Post Content',
            'published': 'Publish Immediately',
        }
```

**Usage in view:**
```python
def post_create(request):
    if request.method == 'POST':
        form = PostForm(request.POST)
        if form.is_valid():
            post = form.save(commit=False)
            post.author = request.user
            post.save()
            return redirect('post_detail', pk=post.pk)
    else:
        form = PostForm()
    return render(request, 'core/post_form.html', {'form': form})
```

---

### 16. **`templates/` Use Cases**

#### ✅ Use Variables
```html
<!DOCTYPE html>
<html>
<head>
    <title>{{ title }}</title>
</head>
<body>
    <h1>{{ message }}</h1>
    
    <!-- Access object attributes -->
    <p>Author: {{ post.author.username }}</p>
    <p>Date: {{ post.created_at|date:"F j, Y" }}</p>
    
    <!-- Access list items -->
    {% for post in posts %}
        <p>{{ forloop.counter }}. {{ post.title }}</p>
    {% endfor %}
</body>
</html>
```

---

#### ✅ Use Tags
```html
<!-- Conditional -->
{% if user.is_authenticated %}
    <p>Welcome, {{ user.username }}!</p>
    <a href="{% url 'logout' %}">Logout</a>
{% else %}
    <a href="{% url 'login' %}">Login</a>
{% endif %}

<!-- For loop -->
{% for post in posts %}
    <article>
        <h2>{{ post.title }}</h2>
        {% if forloop.first %}
            <span class="badge">First Post</span>
        {% endif %}
        {% if forloop.last %}
            <span class="badge">Last Post</span>
        {% endif %}
    </article>
{% empty %}
    <p>No posts yet.</p>
{% endfor %}

<!-- Include -->
{% include 'partials/header.html' %}
{% include 'partials/footer.html' with extra_class="dark" %}

<!-- Extends -->
{% extends 'base.html' %}
{% block content %}
    <p>Page content here</p>
{% endblock %}
```

---

#### ✅ Template Inheritance
**`base.html`:**
```html
<!DOCTYPE html>
<html>
<head>
    <title>{% block title %}My Site{% endblock %}</title>
    {% block extra_head %}{% endblock %}
</head>
<body>
    <header>
        <nav>
            <a href="{% url 'home' %}">Home</a>
            <a href="{% url 'about' %}">About</a>
        </nav>
    </header>
    
    <main>
        {% block content %}{% endblock %}
    </main>
    
    <footer>
        {% block footer %}
            <p>&copy; 2024 My Site</p>
        {% endblock %}
    </footer>
    
    {% block extra_scripts %}{% endblock %}
</body>
</html>
```

**`home.html`:**
```html
{% extends 'base.html' %}

{% block title %}Home - My Site{% endblock %}

{% block content %}
    <h1>Welcome Home</h1>
    <p>{{ message }}</p>
{% endblock %}

{% block extra_scripts %}
    <script src="{% static 'js/home.js' %}"></script>
{% endblock %}
```

---

#### ✅ Loop Over Lists
```html
<!-- Basic loop -->
<ul>
    {% for item in items %}
        <li>{{ item }}</li>
    {% endfor %}
</ul>

<!-- With object attributes -->
{% for post in posts %}
    <article>
        <h2>{{ post.title }}</h2>
        <p>By {{ post.author.username }}</p>
        <p>{{ post.content|truncatewords:20 }}</p>
        <a href="{{ post.get_absolute_url }}">Read more</a>
    </article>
{% endfor %}

<!-- With loop variables -->
{% for post in posts %}
    <p class="{% if forloop.counter|divisibleby:2 %}even{% else %}odd{% endif %}">
        {{ forloop.counter }}. {{ post.title }}
        {% if forloop.revcounter == 1 %}(Last){% endif %}
    </p>
{% endfor %}

<!-- Nested loops -->
{% for category in categories %}
    <h3>{{ category.name }}</h3>
    <ul>
        {% for post in category.post_set.all %}
            <li>{{ post.title }}</li>
        {% endfor %}
    </ul>
{% endfor %}
```

---

#### ✅ Static Files
**Load static:**
```html
{% load static %}

<!-- CSS -->
<link rel="stylesheet" href="{% static 'css/style.css' %}">

<!-- JavaScript -->
<script src="{% static 'js/main.js' %}"></script>

<!-- Images -->
<img src="{% static 'images/logo.png' %}" alt="Logo">

<!-- With version -->
<link rel="stylesheet" href="{% static 'css/style.css' %}?v={{ STATIC_VERSION }}">
```

**In `settings.py`:**
```python
STATIC_URL = 'static/'
STATICFILES_DIRS = [BASE_DIR / 'static']
```

---

### 17. **`static/` Use Cases**

#### ✅ Add Custom CSS
**Create `core/static/core/css/style.css`:**
```css
.container {
    max-width: 1200px;
    margin: 0 auto;
    padding: 0 15px;
}

.btn {
    display: inline-block;
    padding: 10px 20px;
    background-color: #007bff;
    color: white;
    text-decoration: none;
    border-radius: 5px;
}

.btn:hover {
    background-color: #0056b3;
}
```

**In template:**
```html
{% load static %}
<link rel="stylesheet" href="{% static 'core/css/style.css' %}">
```

---

#### ✅ Include JavaScript Libraries
**Create `core/static/core/js/main.js`:**
```javascript
document.addEventListener('DOMContentLoaded', function() {
    // Initialize tooltips
    var tooltipTriggerList = [].slice.call(document.querySelectorAll('[data-toggle="tooltip"]'));
    tooltipTriggerList.map(function(tooltipTriggerEl) {
        return new bootstrap.Tooltip(tooltipTriggerEl);
    });
    
    // Form validation
    var forms = document.querySelectorAll('.needs-validation');
    Array.from(forms).forEach(function(form) {
        form.addEventListener('submit', function(event) {
            if (!form.checkValidity()) {
                event.preventDefault();
                event.stopPropagation();
            }
            form.classList.add('was-validated');
        }, false);
    });
});
```

**In template:**
```html
{% load static %}
<script src="{% static 'core/js/main.js' %}"></script>
```

---

#### ✅ Organize by App
**Structure:**
```
static/
├── core/
│   ├── css/
│   │   └── style.css
│   ├── js/
│   │   └── main.js
│   └── images/
│       └── logo.png
├── blog/
│   ├── css/
│   └── js/
└── admin/
    └── css/
```

**In `settings.py`:**
```python
STATICFILES_DIRS = [
    BASE_DIR / 'static',
]
```

---

## 🎯 **Complete Project Examples**

### Example 1: Blog System
**Models:**
```python
class Post(models.Model):
    title = models.CharField(max_length=200)
    content = models.TextField()
    author = models.ForeignKey(User, on_delete=models.CASCADE)
    created_at = models.DateTimeField(auto_now_add=True)
    published = models.BooleanField(default=False)
```

**Views:**
```python
def post_list(request):
    posts = Post.objects.filter(published=True)
    return render(request, 'blog/post_list.html', {'posts': posts})

def post_detail(request, pk):
    post = get_object_or_404(Post, pk=pk, published=True)
    return render(request, 'blog/post_detail.html', {'post': post})
```

**URLs:**
```python
urlpatterns = [
    path('', post_list, name='post_list'),
    path('post/<int:pk>/', post_detail, name='post_detail'),
]
```

---

### Example 2: E-commerce Product
**Models:**
```python
class Product(models.Model):
    name = models.CharField(max_length=200)
    description = models.TextField()
    price = models.DecimalField(max_digits=10, decimal_places=2)
    stock = models.IntegerField(default=0)
    image = models.ImageField(upload_to='products/')

class Order(models.Model):
    user = models.ForeignKey(User, on_delete=models.CASCADE)
    products = models.ManyToManyField(Product, through='OrderItem')
    created_at = models.DateTimeField(auto_now_add=True)

class OrderItem(models.Model):
    order = models.ForeignKey(Order, on_delete=models.CASCADE)
    product = models.ForeignKey(Product, on_delete=models.CASCADE)
    quantity = models.IntegerField(default=1)
```

---

### Example 3: User Profile System
**Models:**
```python
class Profile(models.Model):
    user = models.OneToOneField(User, on_delete=models.CASCADE)
    bio = models.TextField(blank=True)
    avatar = models.ImageField(upload_to='avatars/', blank=True)
    website = models.URLField(blank=True)
    location = models.CharField(max_length=100, blank=True)
```

**Views:**
```python
@login_required
def profile_view(request):
    profile, created = Profile.objects.get_or_create(user=request.user)
    if request.method == 'POST':
        form = ProfileForm(request.POST, request.FILES, instance=profile)
        if form.is_valid():
            form.save()
            return redirect('profile')
    else:
        form = ProfileForm(instance=profile)
    return render(request, 'profile.html', {'form': form, 'profile': profile})
```

---

## 📚 **Quick Reference Tables**

### Common QuerySet Methods
```python
# Get all objects
Post.objects.all()

# Filter
Post.objects.filter(published=True)
Post.objects.filter(author__username='john')

# Exact match
Post.objects.filter(title__exact='Hello')

# Contains
Post.objects.filter(title__icontains='django')

# Greater than
Post.objects.filter(created_at__gte=timezone.now())

# Order by
Post.objects.order_by('-created_at')

# Limit results
Post.objects.all()[:10]

# Count
Post.objects.count()

# Exists
Post.objects.filter(published=True).exists()

# Delete
Post.objects.filter(published=False).delete()

# Update
Post.objects.filter(published=False).update(published=True)
```

### Common Template Filters
```html
{{ value|default:"fallback" }}
{{ value|length }}
{{ value|lower }}
{{ value|upper }}
{{ value|slugify }}
{{ value|date:"Y-m-d" }}
{{ value|time:"H:i" }}
{{ value|times:3 }}
{{ value|add:10 }}
{{ value|truncatewords:20 }}
{{ value|truncatechars:100 }}
{{ value|linebreaks }}
{{ value|safe }}  # Don't escape HTML
{{ value|length_is:5 }}
{{ value|divisibleby:2 }}
```

### Common Template Tags
```html
{% if condition %}...{% endif %}
{% if condition %}...{% elif other %}...{% else %}...{% endif %}
{% for item in list %}...{% endfor %}
{% for item in list %}...{% empty %}...{% endfor %}
{% include 'template.html' %}
{% extends 'base.html' %}
{% block name %}...{% endblock %}
{% url 'name' arg1 arg2 %}
{% static 'path/file.css' %}
{% load custom_tags %}
{% comment %}...{% endcomment %}
```

---

## 🔧 **Debugging Tips**

### Debug Toolbar
**Install:**
```bash
pip install django-debug-toolbar
```

**Add to `settings.py`:**
```python
INSTALLED_APPS += ['debug_toolbar']

MIDDLEWARE += ['debug_toolbar.middleware.DebugToolbarMiddleware']

INTERNAL_IPS = ['127.0.0.1']
```

**Add to `urls.py`:**
```python
if settings.DEBUG:
    import debug_toolbar
    urlpatterns += [path('__debug__/', include(debug_toolbar.urls))]
```

---

### Django Shell Debugging
```python
python manage.py shell

# Import everything
from django.contrib.auth.models import User
from core.models import Post

# Check data
User.objects.count()
Post.objects.all()[:5]

# Test queries
Post.objects.filter(author__username='john').count()

# Test methods
post = Post.objects.first()
post.get_absolute_url()
```

---

### Logging Errors
**In `settings.py`:**
```python
LOGGING = {
    'version': 1,
    'disable_existing_loggers': False,
    'handlers': {
        'file': {
            'level': 'ERROR',
            'class': 'logging.FileHandler',
            'filename': 'error.log',
        },
    },
    'loggers': {
        'django': {
            'handlers': ['file'],
            'level': 'ERROR',
            'propagate': True,
        },
    },
}
```

---

This comprehensive guide covers every use case with working examples. Save this as your Django reference! 🚀
