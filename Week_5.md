# 📘 Week 5: Class-Based Views & REST APIs

## 🎯 Learning Objectives
By the end of this week, you will:
- Understand the difference between Function-Based Views (FBVs) and Class-Based Views (CBVs)
- Use Django's built-in generic views (ListView, DetailView, CreateView, UpdateView, DeleteView)
- Build a REST API using Django REST Framework
- Implement mixins and custom CBVs
- Handle CRUD operations with CBVs

---

## 📅 Day 1: Introduction to Class-Based Views

### Why Class-Based Views?
FBVs are great for simple pages, but as your views grow, CBVs offer:
- **Reusability** — inherit common patterns
- **Organization** — separate HTTP methods into class methods
- **DRY** — use mixins to share logic

### Your First CBV

**`core/views.py`** — Convert FBVs to CBVs:
```python
from django.views import View
from django.shortcuts import render

# Function-Based View (what you know)
def home(request):
    context = {'title': 'Welcome', 'message': 'Hello from Django!'}
    return render(request, 'core/home.html', context)

# Class-Based View (new way)
class HomeView(View):
    def get(self, request):
        context = {'title': 'Welcome', 'message': 'Hello from Django!'}
        return render(request, 'core/home.html', context)

    def post(self, request):
        # Handle form submissions
        data = request.POST.get('name')
        context = {'title': 'Welcome', 'message': f'Hello, {data}!'}
        return render(request, 'core/home.html', context)
```

**`core/urls.py`** — Wire up the CBV:
```python
from django.urls import path
from . import views

app_name = 'core'

urlpatterns = [
    # FBV style
    # path('', views.home, name='home'),

    # CBV style — note .as_view()
    path('', views.HomeView.as_view(), name='home'),
    path('about/', views.AboutView.as_view(), name='about'),
]
```

### Key Difference: `.as_view()`
CBVs need `.as_view()` in URL patterns — this converts the class into a callable view function.

---

## 📅 Day 2: Generic List & Detail Views

Django provides built-in views for common patterns. No need to write boilerplate!

### ListView — Display a List of Objects

```python
from django.views.generic import ListView
from .models import Post

class PostListView(ListView):
    model = Post
    template_name = 'core/post_list.html'   # default: core/post_list.html
    context_object_name = 'posts'             # default: object_list
    ordering = ['-created_at']                # newest first
    paginate_by = 5                           # built-in pagination!
```

**Template — `core/templates/core/post_list.html`:**
```html
{% extends "core/base.html" %}

{% block content %}
<h1>Blog Posts</h1>

{% for post in posts %}
<article>
    <h2><a href="{% url 'core:post_detail' post.pk %}">{{ post.title }}</a></h2>
    <p class="meta">By {{ post.author.username }} | {{ post.created_at|date:"M d, Y" }}</p>
    <p>{{ post.content|truncatewords:30 }}</p>
</article>
{% empty %}
<p>No posts yet.</p>
{% endfor %}

<!-- Built-in pagination -->
{% if is_paginated %}
<nav>
    {% if page_obj.has_previous %}
        <a href="?page={{ page_obj.previous_page_number }}">← Previous</a>
    {% endif %}

    <span>Page {{ page_obj.number }} of {{ page_obj.paginator.num_pages }}</span>

    {% if page_obj.has_next %}
        <a href="?page={{ page_obj.next_page_number }}">Next →</a>
    {% endif %}
</nav>
{% endif %}
{% endblock %}
```

### DetailView — Display a Single Object

```python
from django.views.generic import DetailView

class PostDetailView(DetailView):
    model = Post
    template_name = 'core/post_detail.html'
    context_object_name = 'post'

    def get_context_data(self, **kwargs):
        """Add extra context (like comments)."""
        context = super().get_context_data(**kwargs)
        context['comments'] = self.object.comments.all()
        context['related_posts'] = Post.objects.filter(
            category=self.object.category
        ).exclude(pk=self.object.pk)[:3]
        return context
```

**Template — `core/templates/core/post_detail.html`:**
```html
{% extends "core/base.html" %}

{% block content %}
<article>
    <h1>{{ post.title }}</h1>
    <p class="meta">
        By {{ post.author.username }} |
        {{ post.created_at|date:"F d, Y" }} |
        Category: {{ post.category.name }}
    </p>

    <div class="content">
        {{ post.content|linebreaks }}
    </div>

    <div class="tags">
        {% for tag in post.tags.all %}
            <span class="tag">{{ tag.name }}</span>
        {% endfor %}
    </div>
</article>

<section class="comments">
    <h3>Comments ({{ comments|length }})</h3>
    {% for comment in comments %}
        <div class="comment">
            <strong>{{ comment.author }}</strong> — {{ comment.created_at|timesince }} ago
            <p>{{ comment.body }}</p>
        </div>
    {% endfor %}
</section>

{% if related_posts %}
<section class="related">
    <h3>Related Posts</h3>
    {% for rpost in related_posts %}
        <a href="{% url 'core:post_detail' rpost.pk %}">{{ rpost.title }}</a>
    {% endfor %}
</section>
{% endif %}
{% endblock %}
```

### URL Configuration for List & Detail

```python
urlpatterns = [
    path('', views.PostListView.as_view(), name='post_list'),
    path('post/<int:pk>/', views.PostDetailView.as_view(), name='post_detail'),
    path('post/<slug:slug>/', views.PostDetailView.as_view(), name='post_detail_slug'),
]
```

---

## 📅 Day 3: Create, Update & Delete Views

### CreateView — Add New Objects

```python
from django.views.generic import CreateView
from django.contrib.auth.mixins import LoginRequiredMixin
from django.urls import reverse_lazy
from .models import Post
from .forms import PostForm

class PostCreateView(LoginRequiredMixin, CreateView):
    model = Post
    form_class = PostForm
    template_name = 'core/post_form.html'
    success_url = reverse_lazy('core:post_list')

    def form_valid(self, form):
        """Auto-set the author to the logged-in user."""
        form.instance.author = self.request.user
        return super().form_valid(form)
```

### UpdateView — Edit Existing Objects

```python
from django.views.generic import UpdateView
from django.contrib.auth.mixins import LoginRequiredMixin, UserPassesTestMixin

class PostUpdateView(LoginRequiredMixin, UserPassesTestMixin, UpdateView):
    model = Post
    form_class = PostForm
    template_name = 'core/post_form.html'

    def test_func(self):
        """Only the author can edit their post."""
        post = self.get_object()
        return self.request.user == post.author

    def get_success_url(self):
        return reverse_lazy('core:post_detail', kwargs={'pk': self.object.pk})
```

### DeleteView — Remove Objects

```python
from django.views.generic import DeleteView

class PostDeleteView(LoginRequiredMixin, UserPassesTestMixin, DeleteView):
    model = Post
    template_name = 'core/post_confirm_delete.html'
    success_url = reverse_lazy('core:post_list')

    def test_func(self):
        post = self.get_object()
        return self.request.user == post.author
```

**Template — `core/templates/core/post_form.html`:**
```html
{% extends "core/base.html" %}

{% block content %}
<h1>{% if form.instance.pk %}Edit Post{% else %}New Post{% endif %}</h1>

<form method="post" enctype="multipart/form-data">
    {% csrf_token %}

    {% for field in form %}
    <div class="form-group">
        <label for="{{ field.id_for_label }}">{{ field.label }}</label>
        {{ field }}
        {% if field.errors %}
            <div class="error">{{ field.errors }}</div>
        {% endif %}
        {% if field.help_text %}
            <small>{{ field.help_text }}</small>
        {% endif %}
    </div>
    {% endfor %}

    <button type="submit">
        {% if form.instance.pk %}Update{% else %}Create{% endif %}
    </button>
    <a href="{% url 'core:post_list' %}">Cancel</a>
</form>
{% endblock %}
```

**Template — `core/templates/core/post_confirm_delete.html`:**
```html
{% extends "core/base.html" %}

{% block content %}
<h1>Delete Post</h1>
<p>Are you sure you want to delete "<strong>{{ object.title }}</strong>"?</p>
<p>This action cannot be undone.</p>

<form method="post">
    {% csrf_token %}
    <button type="submit" class="btn-danger">Yes, Delete</button>
    <a href="{% url 'core:post_detail' object.pk %}">Cancel</a>
</form>
{% endblock %}
```

### Complete CRUD URLs

```python
urlpatterns = [
    path('', views.PostListView.as_view(), name='post_list'),
    path('post/<int:pk>/', views.PostDetailView.as_view(), name='post_detail'),
    path('post/new/', views.PostCreateView.as_view(), name='post_create'),
    path('post/<int:pk>/edit/', views.PostUpdateView.as_view(), name='post_update'),
    path('post/<int:pk>/delete/', views.PostDeleteView.as_view(), name='post_delete'),
]
```

---

## 📅 Day 4: Mixins & Custom CBVs

### Understanding Mixins

Mixins add reusable behavior to views. Django provides several:

```python
from django.contrib.auth.mixins import (
    LoginRequiredMixin,       # Requires login
    PermissionRequiredMixin,  # Requires specific permission
    UserPassesTestMixin,      # Custom test function
)
```

### Creating Custom Mixins

```python
# core/mixins.py

from django.contrib import messages

class SuccessMessageMixin:
    """Add a success message after form submission."""
    success_message = ""

    def form_valid(self, form):
        response = super().form_valid(form)
        if self.success_message:
            messages.success(self.request, self.success_message)
        return response


class AuthorRequiredMixin:
    """Ensure only the object author can access the view."""
    def dispatch(self, request, *args, **kwargs):
        obj = self.get_object()
        if obj.author != request.user:
            messages.error(request, "You don't have permission to do that.")
            from django.shortcuts import redirect
            return redirect('core:post_list')
        return super().dispatch(request, *args, **kwargs)


class CategoryContextMixin:
    """Add categories to every view's context."""
    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        from .models import Category
        context['categories'] = Category.objects.all()
        return context
```

### Using Multiple Mixins

```python
class PostCreateView(LoginRequiredMixin, SuccessMessageMixin, CategoryContextMixin, CreateView):
    model = Post
    form_class = PostForm
    template_name = 'core/post_form.html'
    success_message = "Post created successfully!"
    success_url = reverse_lazy('core:post_list')

    def form_valid(self, form):
        form.instance.author = self.request.user
        return super().form_valid(form)
```

### Mixin Order Matters (MRO)
```
Most Specific → Least Specific → Base View

LoginRequiredMixin → SuccessMessageMixin → CategoryContextMixin → CreateView
```
Mixins should be listed **left to right**, with the base view class last.

---

## 📅 Day 5: Introduction to Django REST Framework

### Installation

```bash
pip install djangorestframework
pip freeze > requirements.txt
```

**`myproject/settings.py`:**
```python
INSTALLED_APPS = [
    # ...
    'rest_framework',
    'core',
]

# Optional: Default settings
REST_FRAMEWORK = {
    'DEFAULT_PAGINATION_CLASS': 'rest_framework.pagination.PageNumberPagination',
    'PAGE_SIZE': 10,
    'DEFAULT_PERMISSION_CLASSES': [
        'rest_framework.permissions.IsAuthenticatedOrReadOnly',
    ],
}
```

### Step 1: Create Serializers

Serializers convert model instances to JSON and validate incoming data.

```python
# core/serializers.py

from rest_framework import serializers
from .models import Post, Category, Comment

class CategorySerializer(serializers.ModelSerializer):
    class Meta:
        model = Category
        fields = ['id', 'name', 'slug']


class CommentSerializer(serializers.ModelSerializer):
    class Meta:
        model = Comment
        fields = ['id', 'author', 'body', 'created_at']
        read_only_fields = ['created_at']


class PostListSerializer(serializers.ModelSerializer):
    """Lightweight serializer for list views."""
    author = serializers.StringRelatedField()
    category = CategorySerializer(read_only=True)

    class Meta:
        model = Post
        fields = ['id', 'title', 'slug', 'author', 'category', 'created_at']


class PostDetailSerializer(serializers.ModelSerializer):
    """Full serializer with nested comments."""
    author = serializers.StringRelatedField()
    category = CategorySerializer(read_only=True)
    comments = CommentSerializer(many=True, read_only=True)

    class Meta:
        model = Post
        fields = [
            'id', 'title', 'slug', 'content', 'author',
            'category', 'tags', 'created_at', 'updated_at', 'comments'
        ]


class PostCreateSerializer(serializers.ModelSerializer):
    """Serializer for creating/updating posts."""
    class Meta:
        model = Post
        fields = ['title', 'content', 'category', 'tags']

    def create(self, validated_data):
        tags = validated_data.pop('tags', [])
        validated_data['author'] = self.context['request'].user
        post = Post.objects.create(**validated_data)
        post.tags.set(tags)
        return post
```

### Step 2: Create API Views

```python
# core/api_views.py

from rest_framework import generics, permissions, filters
from rest_framework.decorators import api_view
from rest_framework.response import Response
from .models import Post, Category
from .serializers import (
    PostListSerializer, PostDetailSerializer,
    PostCreateSerializer, CategorySerializer
)


class PostListAPIView(generics.ListCreateAPIView):
    """
    GET  /api/posts/     — List all posts
    POST /api/posts/     — Create a new post
    """
    queryset = Post.objects.select_related('author', 'category').all()
    filter_backends = [filters.SearchFilter, filters.OrderingFilter]
    search_fields = ['title', 'content']
    ordering_fields = ['created_at', 'title']
    ordering = ['-created_at']

    def get_serializer_class(self):
        if self.request.method == 'POST':
            return PostCreateSerializer
        return PostListSerializer


class PostDetailAPIView(generics.RetrieveUpdateDestroyAPIView):
    """
    GET    /api/posts/<pk>/  — Retrieve a post
    PUT    /api/posts/<pk>/  — Update a post
    DELETE /api/posts/<pk>/  — Delete a post
    """
    queryset = Post.objects.all()

    def get_serializer_class(self):
        if self.request.method in ['PUT', 'PATCH']:
            return PostCreateSerializer
        return PostDetailSerializer


class CategoryListAPIView(generics.ListAPIView):
    """GET /api/categories/ — List all categories"""
    queryset = Category.objects.all()
    serializer_class = CategorySerializer


@api_view(['GET'])
def api_overview(request):
    """API root with available endpoints."""
    return Response({
        'posts': '/api/posts/',
        'post_detail': '/api/posts/<id>/',
        'categories': '/api/categories/',
    })
```

### Step 3: API URL Configuration

```python
# core/api_urls.py

from django.urls import path
from . import api_views

urlpatterns = [
    path('', api_views.api_overview, name='api_overview'),
    path('posts/', api_views.PostListAPIView.as_view(), name='api_post_list'),
    path('posts/<int:pk>/', api_views.PostDetailAPIView.as_view(), name='api_post_detail'),
    path('categories/', api_views.CategoryListAPIView.as_view(), name='api_category_list'),
]
```

**`myproject/urls.py`:**
```python
from django.contrib import admin
from django.urls import path, include

urlpatterns = [
    path('admin/', admin.site.urls),
    path('', include('core.urls')),
    path('api/', include('core.api_urls')),           # API endpoints
    path('api-auth/', include('rest_framework.urls')), # Login for browsable API
]
```

### Step 4: Test Your API

```bash
# List all posts
curl http://127.0.0.1:8000/api/posts/

# Get a single post
curl http://127.0.0.1:8000/api/posts/1/

# Create a post (authenticated)
curl -X POST http://127.0.0.1:8000/api/posts/ \
    -H "Content-Type: application/json" \
    -u admin:yourpassword \
    -d '{"title": "API Post", "content": "Created via API", "category": 1}'

# Search posts
curl http://127.0.0.1:8000/api/posts/?search=django

# Or just open http://127.0.0.1:8000/api/ in your browser for the Browsable API!
```

---

## 📅 Day 6: ViewSets & Routers (Advanced DRF)

### ViewSets — Combine List/Detail into One Class

```python
# core/api_views.py

from rest_framework import viewsets, permissions

class PostViewSet(viewsets.ModelViewSet):
    """
    Complete CRUD API for Posts.
    Automatically provides: list, create, retrieve, update, partial_update, destroy
    """
    queryset = Post.objects.select_related('author', 'category').all()
    filter_backends = [filters.SearchFilter, filters.OrderingFilter]
    search_fields = ['title', 'content']
    ordering = ['-created_at']

    def get_serializer_class(self):
        if self.action in ['create', 'update', 'partial_update']:
            return PostCreateSerializer
        if self.action == 'retrieve':
            return PostDetailSerializer
        return PostListSerializer

    def get_permissions(self):
        if self.action in ['create', 'update', 'partial_update', 'destroy']:
            return [permissions.IsAuthenticated()]
        return [permissions.AllowAny()]

    def perform_create(self, serializer):
        serializer.save(author=self.request.user)
```

### Routers — Auto-generate URLs

```python
# core/api_urls.py

from django.urls import path, include
from rest_framework.routers import DefaultRouter
from . import api_views

router = DefaultRouter()
router.register(r'posts', api_views.PostViewSet, basename='post')

urlpatterns = [
    path('', include(router.urls)),
    path('categories/', api_views.CategoryListAPIView.as_view(), name='api_category_list'),
]
```

The router automatically creates:
| URL Pattern | HTTP Method | Action |
|------------|-------------|--------|
| `/api/posts/` | GET | List all posts |
| `/api/posts/` | POST | Create a post |
| `/api/posts/{id}/` | GET | Retrieve a post |
| `/api/posts/{id}/` | PUT | Update a post |
| `/api/posts/{id}/` | PATCH | Partial update |
| `/api/posts/{id}/` | DELETE | Delete a post |

---

## 📅 Day 7: CBV vs FBV Decision Guide

### When to Use Each

| Scenario | Use FBV | Use CBV |
|----------|---------|---------|
| Simple page with no logic | ✅ | |
| CRUD operations | | ✅ |
| Multiple HTTP methods (GET/POST) | | ✅ |
| One-off custom logic | ✅ | |
| Reusable patterns across views | | ✅ |
| API endpoints | | ✅ (ViewSets) |
| Quick prototyping | ✅ | |
| Large project with many similar views | | ✅ |

### Generic Views Quick Reference

| View | Purpose | Key Attributes |
|------|---------|---------------|
| `View` | Base class | Override `get()`, `post()`, etc. |
| `TemplateView` | Render a template | `template_name` |
| `ListView` | List of objects | `model`, `paginate_by` |
| `DetailView` | Single object | `model`, `slug_field` |
| `CreateView` | Create form | `model`, `form_class`, `success_url` |
| `UpdateView` | Edit form | `model`, `form_class` |
| `DeleteView` | Confirm delete | `model`, `success_url` |
| `FormView` | Generic form | `form_class`, `success_url` |
| `RedirectView` | Redirect | `url`, `pattern_name` |

---

## ✅ Week 5 Checklist

- [ ] Converted at least one FBV to a CBV
- [ ] Created a ListView with pagination
- [ ] Created a DetailView with extra context
- [ ] Implemented full CRUD with Create/Update/DeleteView
- [ ] Created a custom mixin
- [ ] Installed Django REST Framework
- [ ] Created serializers for your models
- [ ] Built API endpoints (list, detail, create)
- [ ] Tested the browsable API in the browser
- [ ] Understand when to use FBV vs CBV

---

## 🏆 Week 5 Challenges

1. **Dashboard View**: Create a CBV that shows the logged-in user's posts, comment count, and recent activity
2. **API Filtering**: Add category filtering to the posts API (`/api/posts/?category=django`)
3. **Nested Router**: Create a nested API where comments are under posts (`/api/posts/1/comments/`)
4. **Custom Action**: Add a ViewSet action to publish/unpublish posts (`/api/posts/1/publish/`)

---

## 📚 Resources

- [Django CBV Documentation](https://docs.djangoproject.com/en/stable/topics/class-based-views/)
- [Classy Class-Based Views](https://ccbv.co.uk/) — Interactive CBV reference
- [Django REST Framework Tutorial](https://www.django-rest-framework.org/tutorial/quickstart/)
- [DRF Serializers Guide](https://www.django-rest-framework.org/api-guide/serializers/)
