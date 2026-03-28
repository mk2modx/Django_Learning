# 🎓 Week 3: Dynamic Content, Detail Views & Pagination

**Goal:** Create dynamic pages with detail views, implement pagination, handle form submissions, and build a complete blog listing system.

---

## 📋 **Learning Objectives**

By the end of Week 3, you will be able to:
- ✅ Create detail views for displaying single objects
- ✅ Implement URL parameters and dynamic routing
- ✅ Build pagination for large datasets
- ✅ Handle 404 errors gracefully
- ✅ Create archive and category pages
- ✅ Implement search and filter functionality

---

## 📚 **Day 1: Detail Views & URL Parameters**

### **Concept: Dynamic URLs**

Dynamic URLs allow you to create URLs with parameters that change based on the content being displayed.

**Example:** `/posts/123/` where `123` is the post ID

---

### **Exercise 3.1: Create Post Detail View**

**Step 1:** Add the view in `core/views.py`:

```python
from django.shortcuts import render, get_object_or_404
from django.http import Http404
from .models import Post, Category, Tag

def post_detail(request, pk):
    """Display a single post"""
    
    # Get the post or raise 404
    post = get_object_or_404(Post, pk=pk, status='published')
    
    # Increment view count
    post.increment_views()
    
    # Get related posts
    related_posts = Post.objects.filter(
        category=post.category,
        status='published'
    ).exclude(pk=post.pk)[:3]
    
    # Get comments
    comments = post.comments.filter(is_approved=True)
    
    context = {
        'title': post.title,
        'post': post,
        'related_posts': related_posts,
        'comments': comments,
    }
    
    return render(request, 'core/post_detail.html', context)
```

---

### **Exercise 3.2: Create URL Pattern**

**Update `core/urls.py`:**

```python
from django.urls import path
from . import views

urlpatterns = [
    path('', views.home, name='home'),
    path('about/', views.about, name='about'),
    path('contact/', views.contact, name='contact'),
    path('services/', views.services, name='services'),
    path('portfolio/', views.portfolio, name='portfolio'),
    
    # Post detail view with URL parameter
    path('posts/<int:pk>/', views.post_detail, name='post_detail'),
    
    # Alternative: using slug instead of ID
    path('blog/<slug:slug>/', views.post_detail_by_slug, name='post_detail_slug'),
]
```

**Add the slug-based view:**

```python
def post_detail_by_slug(request, slug):
    """Display post by slug (SEO-friendly)"""
    post = get_object_or_404(Post, slug=slug, status='published')
    post.increment_views()
    
    context = {
        'title': post.title,
        'post': post,
    }
    
    return render(request, 'core/post_detail.html', context)
```

---

### **Exercise 3.3: Create Post Detail Template**

**Create `core/templates/core/post_detail.html`:**

```html
{% extends 'core/base.html' %}

{% block title %}{{ post.title }}{% endblock %}

{% block content %}
<article class="post-detail" style="max-width: 800px; margin: 0 auto;">
    <!-- Post Header -->
    <header style="margin-bottom: 2rem;">
        <div style="display: flex; gap: 1rem; margin-bottom: 1rem; flex-wrap: wrap;">
            {% if post.category %}
            <span style="background: #3498db; color: white; padding: 0.3rem 0.8rem; border-radius: 20px; font-size: 0.9rem;">
                <a href="{% url 'category_posts' post.category.slug %}" style="color: white; text-decoration: none;">
                    {{ post.category.name }}
                </a>
            </span>
            {% endif %}
            
            <span style="background: #95a5a6; color: white; padding: 0.3rem 0.8rem; border-radius: 20px; font-size: 0.9rem;">
                {{ post.status|capfirst }}
            </span>
        </div>
        
        <h1 style="font-size: 2.5rem; color: #2c3e50; margin-bottom: 1rem;">{{ post.title }}</h1>
        
        <div style="display: flex; gap: 2rem; color: #7f8c8d; font-size: 0.9rem; flex-wrap: wrap;">
            <span>👤 {{ post.author }}</span>
            <span>📅 {{ post.published_date|date:"F j, Y" }}</span>
            <span>👁️ {{ post.views }} views</span>
        </div>
    </header>
    
    <!-- Post Excerpt -->
    {% if post.excerpt %}
    <blockquote style="background: #f8f9fa; border-left: 4px solid #3498db; padding: 1.5rem; margin: 2rem 0; font-style: italic; font-size: 1.1rem;">
        {{ post.excerpt }}
    </blockquote>
    {% endif %}
    
    <!-- Post Content -->
    <div class="post-content" style="line-height: 1.8; font-size: 1.1rem; margin: 2rem 0;">
        {{ post.content|linebreaks }}
    </div>
    
    <!-- Tags -->
    {% if post.tags.all %}
    <div style="margin: 2rem 0;">
        <strong style="color: #2c3e50;">Tags:</strong>
        <div style="display: flex; gap: 0.5rem; flex-wrap: wrap; margin-top: 0.5rem;">
            {% for tag in post.tags.all %}
            <a href="{% url 'tag_posts' tag.slug %}" 
               style="background: #e8f4fd; color: #2980b9; padding: 0.3rem 0.8rem; border-radius: 20px; text-decoration: none; font-size: 0.9rem;">
                #{{ tag.name }}
            </a>
            {% endfor %}
        </div>
    </div>
    {% endif %}
    
    <!-- Share Buttons -->
    <div style="margin: 2rem 0; padding: 1.5rem; background: #f8f9fa; border-radius: 10px;">
        <strong style="color: #2c3e50;">Share this post:</strong>
        <div style="display: flex; gap: 1rem; margin-top: 1rem;">
            <a href="https://twitter.com/intent/tweet?text={{ post.title|urlencode }}&url={{ request.build_absolute_uri|urlencode }}" 
               target="_blank" 
               style="background: #1da1f2; color: white; padding: 0.5rem 1rem; border-radius: 5px; text-decoration: none;">
               Twitter
            </a>
            <a href="https://www.facebook.com/sharer/sharer.php?u={{ request.build_absolute_uri|urlencode }}" 
               target="_blank" 
               style="background: #4267b2; color: white; padding: 0.5rem 1rem; border-radius: 5px; text-decoration: none;">
               Facebook
            </a>
            <a href="https://www.linkedin.com/shareArticle?mini=true&url={{ request.build_absolute_uri|urlencode }}" 
               target="_blank" 
               style="background: #0077b5; color: white; padding: 0.5rem 1rem; border-radius: 5px; text-decoration: none;">
               LinkedIn
            </a>
        </div>
    </div>
    
    <!-- Comments Section -->
    <section style="margin-top: 3rem; padding-top: 2rem; border-top: 2px solid #eee;">
        <h2 style="color: #2c3e50; margin-bottom: 1.5rem;">
            Comments ({{ comments.count }})
        </h2>
        
        {% if comments %}
        <div class="comments-list" style="margin-bottom: 2rem;">
            {% for comment in comments %}
            <div class="comment" style="background: #f8f9fa; padding: 1.5rem; border-radius: 10px; margin-bottom: 1rem;">
                <div style="display: flex; justify-content: space-between; margin-bottom: 1rem;">
                    <strong style="color: #2c3e50;">{{ comment.author_name }}</strong>
                    <span style="color: #7f8c8d; font-size: 0.9rem;">{{ comment.created_at|date:"F j, Y g:i A" }}</span>
                </div>
                <p style="color: #555; line-height: 1.6;">{{ comment.content|linebreaks }}</p>
            </div>
            {% endfor %}
        </div>
        {% else %}
        <p style="color: #7f8c8d; text-align: center; padding: 2rem;">No comments yet. Be the first to comment!</p>
        {% endif %}
        
        <!-- Comment Form -->
        <div class="comment-form" style="background: white; padding: 2rem; border-radius: 10px; box-shadow: 0 2px 5px rgba(0,0,0,0.1);">
            <h3 style="color: #2c3e50; margin-bottom: 1rem;">Leave a Comment</h3>
            <form method="post" action="{% url 'add_comment' post.pk %}">
                {% csrf_token %}
                <div style="margin-bottom: 1rem;">
                    <input type="text" name="author_name" placeholder="Your Name" required 
                           style="width: 100%; padding: 0.8rem; border: 1px solid #ddd; border-radius: 5px;">
                </div>
                <div style="margin-bottom: 1rem;">
                    <input type="email" name="author_email" placeholder="Your Email" required 
                           style="width: 100%; padding: 0.8rem; border: 1px solid #ddd; border-radius: 5px;">
                </div>
                <div style="margin-bottom: 1rem;">
                    <textarea name="content" rows="5" placeholder="Your Comment" required 
                              style="width: 100%; padding: 0.8rem; border: 1px solid #ddd; border-radius: 5px;"></textarea>
                </div>
                <button type="submit" style="background: #3498db; color: white; padding: 0.8rem 2rem; border: none; border-radius: 5px; cursor: pointer;">
                    Submit Comment
                </button>
            </form>
        </div>
    </section>
    
    <!-- Navigation -->
    <nav style="display: flex; justify-content: space-between; margin-top: 3rem; padding-top: 2rem; border-top: 2px solid #eee;">
        {% if post.get_previous_by_published_date %}
        <a href="{% url 'post_detail' post.get_previous_by_published_date.pk %}" 
           style="background: #3498db; color: white; padding: 1rem 2rem; border-radius: 5px; text-decoration: none;">
           ← Previous Post
        </a>
        {% else %}
        <span></span>
        {% endif %}
        
        <a href="{% url 'home' %}" 
           style="background: #2c3e50; color: white; padding: 1rem 2rem; border-radius: 5px; text-decoration: none;">
           Back to Home
        </a>
        
        {% if post.get_next_by_published_date %}
        <a href="{% url 'post_detail' post.get_next_by_published_date.pk %}" 
           style="background: #3498db; color: white; padding: 1rem 2rem; border-radius: 5px; text-decoration: none;">
           Next Post →
        </a>
        {% else %}
        <span></span>
        {% endif %}
    </nav>
</article>

<!-- Related Posts -->
{% if related_posts %}
<section style="max-width: 800px; margin: 3rem auto;">
    <h2 style="color: #2c3e50; margin-bottom: 1.5rem;">Related Posts</h2>
    <div style="display: grid; grid-template-columns: repeat(auto-fit, minmax(250px, 1fr)); gap: 1.5rem;">
        {% for related_post in related_posts %}
        <div style="background: white; border-radius: 10px; overflow: hidden; box-shadow: 0 2px 5px rgba(0,0,0,0.1);">
            <a href="{{ related_post.get_absolute_url }}" style="text-decoration: none; color: inherit;">
                <div style="padding: 1.5rem;">
                    <h3 style="color: #3498db; margin-bottom: 0.5rem;">{{ related_post.title }}</h3>
                    <p style="color: #7f8c8d; font-size: 0.9rem;">{{ related_post.published_date|date:"F j, Y" }}</p>
                </div>
            </a>
        </div>
        {% endfor %}
    </div>
</section>
{% endif %}
{% endblock %}
```

---

### **Exercise 3.4: Add Comment Submission View**

**Add to `core/views.py`:**

```python
from django.shortcuts import redirect, get_object_or_404
from django.contrib import messages

def add_comment(request, pk):
    """Add a comment to a post"""
    post = get_object_or_404(Post, pk=pk)
    
    if request.method == 'POST':
        author_name = request.POST.get('author_name')
        author_email = request.POST.get('author_email')
        content = request.POST.get('content')
        
        if author_name and author_email and content:
            Comment.objects.create(
                post=post,
                author_name=author_name,
                author_email=author_email,
                content=content,
                is_approved=False  # Requires admin approval
            )
            messages.success(request, 'Comment submitted! It will appear after approval.')
        else:
            messages.error(request, 'Please fill in all fields.')
    
    return redirect('post_detail', pk=post.pk)
```

**Add URL pattern:**

```python
path('posts/<int:pk>/comment/', views.add_comment, name='add_comment'),
```

---

## 📚 **Day 2: Pagination**

### **Concept: Pagination**

Pagination divides large datasets into smaller, manageable pages. This improves performance and user experience.

---

### **Exercise 3.5: Implement Pagination**

**Update `core/views.py`:**

```python
from django.core.paginator import Paginator, EmptyPage, PageNotAnInteger

def home(request):
    """Home page with paginated posts"""
    
    # Get all published posts
    posts = Post.objects.filter(status='published')
    
    # Create paginator
    paginator = Paginator(posts, 6)  # 6 posts per page
    
    # Get page number from URL
    page_number = request.GET.get('page', 1)
    
    # Get posts for current page
    try:
        posts_page = paginator.page(page_number)
    except PageNotAnInteger:
        posts_page = paginator.page(1)
    except EmptyPage:
        posts_page = paginator.page(paginator.num_pages)
    
    context = {
        'title': '🚀 My Awesome Django Blog',
        'message': 'Welcome to my personal blog!',
        'posts': posts_page,
        'paginator': paginator,
    }
    
    return render(request, 'core/home.html', context)
```

---

### **Exercise 3.6: Update Home Template with Pagination**

**Update `core/templates/core/home.html`:**

```html
{% extends 'core/base.html' %}

{% block title %}{{ title }}{% endblock %}

{% block content %}
<div class="container">
    <header style="background: white; padding: 2rem; border-radius: 10px; margin-bottom: 2rem; box-shadow: 0 2px 5px rgba(0,0,0,0.1);">
        <h1 style="color: #2c3e50; margin-bottom: 1rem;">{{ title }}</h1>
        <p style="font-size: 1.2rem; color: #555;">{{ message }}</p>
    </header>
    
    <!-- Posts List -->
    <section>
        <h2 style="color: #2c3e50; margin-bottom: 1.5rem;">Recent Posts</h2>
        
        {% for post in posts %}
        <article style="background: white; padding: 1.5rem; margin-bottom: 1rem; border-radius: 10px; box-shadow: 0 2px 5px rgba(0,0,0,0.1);">
            <h3 style="color: #3498db; margin-bottom: 0.5rem;">
                <a href="{{ post.get_absolute_url }}" style="color: #3498db; text-decoration: none;">
                    {{ post.title }}
                </a>
            </h3>
            <p style="color: #7f8c8d; font-size: 0.9rem; margin-bottom: 1rem;">
                By {{ post.author }} on {{ post.published_date|date:"F j, Y" }}
            </p>
            <p style="color: #555; margin-bottom: 1rem;">{{ post.excerpt|truncatewords:30 }}</p>
            <a href="{{ post.get_absolute_url }}" class="btn">Read More</a>
        </article>
        {% empty %}
        <p style="color: #7f8c8d; text-align: center; padding: 2rem;">No posts available.</p>
        {% endfor %}
    </section>
    
    <!-- Pagination -->
    {% if paginator.num_pages > 1 %}
    <nav style="margin: 2rem 0; display: flex; justify-content: center; align-items: center; gap: 0.5rem;">
        {% if posts.has_previous %}
        <a href="?page={{ posts.previous_page_number }}" 
           style="background: #3498db; color: white; padding: 0.5rem 1rem; border-radius: 5px; text-decoration: none;">
           Previous
        </a>
        {% else %}
        <span style="background: #bdc3c7; color: white; padding: 0.5rem 1rem; border-radius: 5px;">Previous</span>
        {% endif %}
        
        <span style="color: #7f8c8d;">
            Page {{ posts.number }} of {{ paginator.num_pages }}
        </span>
        
        {% if posts.has_next %}
        <a href="?page={{ posts.next_page_number }}" 
           style="background: #3498db; color: white; padding: 0.5rem 1rem; border-radius: 5px; text-decoration: none;">
           Next
        </a>
        {% else %}
        <span style="background: #bdc3c7; color: white; padding: 0.5rem 1rem; border-radius: 5px;">Next</span>
        {% endif %}
    </nav>
    {% endif %}
</div>
{% endblock %}
```

---

### **Exercise 3.7: Advanced Pagination with Bootstrap-like Styles**

**Create `core/templates/core/partials/pagination.html`:**

```html
<nav aria-label="Post navigation">
    <ul style="display: flex; list-style: none; gap: 0.5rem; justify-content: center; margin: 2rem 0;">
        {% if page_obj.has_previous %}
        <li>
            <a href="?page=1" 
               style="background: #3498db; color: white; padding: 0.5rem 1rem; border-radius: 5px; text-decoration: none;">
               First
            </a>
        </li>
        <li>
            <a href="?page={{ page_obj.previous_page_number }}" 
               style="background: #3498db; color: white; padding: 0.5rem 1rem; border-radius: 5px; text-decoration: none;">
               Previous
            </a>
        </li>
        {% endif %}
        
        {% for num in paginator.page_range %}
        {% if page_obj.number == num %}
        <li>
            <span style="background: #2c3e50; color: white; padding: 0.5rem 1rem; border-radius: 5px;">
                {{ num }}
            </span>
        </li>
        {% elif num > page_obj.number|add:'-3' and num < page_obj.number|add:'3' %}
        <li>
            <a href="?page={{ num }}" 
               style="background: #ecf0f1; color: #2c3e50; padding: 0.5rem 1rem; border-radius: 5px; text-decoration: none;">
               {{ num }}
            </a>
        </li>
        {% endif %}
        {% endfor %}
        
        {% if page_obj.has_next %}
        <li>
            <a href="?page={{ page_obj.next_page_number }}" 
               style="background: #3498db; color: white; padding: 0.5rem 1rem; border-radius: 5px; text-decoration: none;">
               Next
            </a>
        </li>
        <li>
            <a href="?page={{ paginator.num_pages }}" 
               style="background: #3498db; color: white; padding: 0.5rem 1rem; border-radius: 5px; text-decoration: none;">
               Last
            </a>
        </li>
        {% endif %}
    </ul>
</nav>
```

**Use in template:**

```html
{% include 'core/partials/pagination.html' with page_obj=posts %}
```

---

## 📚 **Day 3: Archive & Category Views**

### **Exercise 3.8: Create Category View**

**Add to `core/views.py`:**

```python
def category_posts(request, slug):
    """Display all posts in a category"""
    category = get_object_or_404(Category, slug=slug)
    posts = Post.objects.filter(category=category, status='published')
    
    # Pagination
    paginator = Paginator(posts, 6)
    page_number = request.GET.get('page', 1)
    posts_page = paginator.get_page(page_number)
    
    context = {
        'title': f'{category.name} - Blog Posts',
        'category': category,
        'posts': posts_page,
        'paginator': paginator,
    }
    
    return render(request, 'core/category.html', context)
```

**Add URL pattern:**

```python
path('category/<slug:slug>/', views.category_posts, name='category_posts'),
```

**Create `core/templates/core/category.html`:**

```html
{% extends 'core/base.html' %}

{% block title %}{{ title }}{% endblock %}

{% block content %}
<div class="container">
    <header style="background: linear-gradient(135deg, #667eea 0%, #764ba2 100%); color: white; padding: 3rem 1rem; text-align: center; border-radius: 10px; margin-bottom: 2rem;">
        <h1 style="font-size: 2.5rem; margin-bottom: 1rem;">{{ category.name }}</h1>
        <p style="font-size: 1.2rem; opacity: 0.9;">{{ category.description }}</p>
        <p style="margin-top: 1rem;">{{ posts.paginator.count }} posts in this category</p>
    </header>
    
    <section>
        {% for post in posts %}
        <article style="background: white; padding: 1.5rem; margin-bottom: 1rem; border-radius: 10px; box-shadow: 0 2px 5px rgba(0,0,0,0.1);">
            <h3 style="color: #3498db; margin-bottom: 0.5rem;">
                <a href="{{ post.get_absolute_url }}" style="color: #3498db; text-decoration: none;">
                    {{ post.title }}
                </a>
            </h3>
            <p style="color: #7f8c8d; font-size: 0.9rem;">{{ post.published_date|date:"F j, Y" }}</p>
            <p>{{ post.excerpt|truncatewords:30 }}</p>
            <a href="{{ post.get_absolute_url }}" class="btn">Read More</a>
        </article>
        {% empty %}
        <p style="color: #7f8c8d; text-align: center; padding: 2rem;">No posts in this category.</p>
        {% endfor %}
    </section>
    
    {% include 'core/partials/pagination.html' with page_obj=posts %}
</div>
{% endblock %}
```

---

### **Exercise 3.9: Create Tag View**

**Add to `core/views.py`:**

```python
def tag_posts(request, slug):
    """Display all posts with a specific tag"""
    tag = get_object_or_404(Tag, slug=slug)
    posts = Post.objects.filter(tags=tag, status='published')
    
    paginator = Paginator(posts, 6)
    page_number = request.GET.get('page', 1)
    posts_page = paginator.get_page(page_number)
    
    context = {
        'title': f'Posts tagged with "{tag.name}"',
        'tag': tag,
        'posts': posts_page,
        'paginator': paginator,
    }
    
    return render(request, 'core/tag.html', context)
```

**Add URL pattern:**

```python
path('tag/<slug:slug>/', views.tag_posts, name='tag_posts'),
```

**Create `core/templates/core/tag.html`:**

```html
{% extends 'core/base.html' %}

{% block title %}{{ title }}{% endblock %}

{% block content %}
<div class="container">
    <header style="background: linear-gradient(135deg, #11998e 0%, #38ef7d 100%); color: white; padding: 3rem 1rem; text-align: center; border-radius: 10px; margin-bottom: 2rem;">
        <h1 style="font-size: 2.5rem; margin-bottom: 1rem;">#{{ tag.name }}</h1>
        <p style="font-size: 1.2rem;">{{ posts.paginator.count }} posts with this tag</p>
    </header>
    
    <section>
        {% for post in posts %}
        <article style="background: white; padding: 1.5rem; margin-bottom: 1rem; border-radius: 10px; box-shadow: 0 2px 5px rgba(0,0,0,0.1);">
            <h3 style="color: #3498db; margin-bottom: 0.5rem;">
                <a href="{{ post.get_absolute_url }}" style="color: #3498db; text-decoration: none;">
                    {{ post.title }}
                </a>
            </h3>
            <p style="color: #7f8c8d; font-size: 0.9rem;">{{ post.published_date|date:"F j, Y" }}</p>
            <p>{{ post.excerpt|truncatewords:30 }}</p>
            <a href="{{ post.get_absolute_url }}" class="btn">Read More</a>
        </article>
        {% empty %}
        <p style="color: #7f8c8d; text-align: center; padding: 2rem;">No posts with this tag.</p>
        {% endfor %}
    </section>
    
    {% include 'core/partials/pagination.html' with page_obj=posts %}
</div>
{% endblock %}
```

---

### **Exercise 3.10: Create Archive View**

**Add to `core/views.py`:**

```python
from django.db.models import Count

def archive(request):
    """Display posts grouped by year and month"""
    
    # Get posts with year and month annotations
    posts = Post.objects.filter(
        status='published'
    ).annotate(
        year=models.F('published_date__year'),
        month=models.F('published_date__month')
    ).order_by('-published_date')
    
    # Group by year
    from itertools import groupby
    from django.utils.dateformat import N, Y
    
    archive_data = []
    for year, posts_in_year in groupby(posts, key=lambda p: p.published_date.year):
        posts_list = list(posts_in_year)
        archive_data.append({
            'year': year,
            'posts': posts_list,
            'count': len(posts_list),
        })
    
    context = {
        'title': 'Archive',
        'archive_data': archive_data,
    }
    
    return render(request, 'core/archive.html', context)
```

**Add URL pattern:**

```python
path('archive/', views.archive, name='archive'),
```

**Create `core/templates/core/archive.html`:**

```html
{% extends 'core/base.html' %}

{% block title %}{{ title }}{% endblock %}

{% block content %}
<div class="container">
    <header style="background: white; padding: 2rem; border-radius: 10px; margin-bottom: 2rem; box-shadow: 0 2px 5px rgba(0,0,0,0.1);">
        <h1 style="color: #2c3e50; margin-bottom: 1rem;">{{ title }}</h1>
        <p style="color: #555;">Browse all posts by year</p>
    </header>
    
    <section>
        {% for year_data in archive_data %}
        <div style="margin-bottom: 2rem;">
            <h2 style="color: #2c3e50; margin-bottom: 1rem; border-bottom: 2px solid #3498db; padding-bottom: 0.5rem;">
                {{ year_data.year }} <span style="color: #7f8c8d; font-size: 0.9rem;">({{ year_data.count }} posts)</span>
            </h2>
            
            <ul style="list-style: none; padding: 0;">
                {% for post in year_data.posts %}
                <li style="padding: 0.5rem 0; border-bottom: 1px solid #eee;">
                    <a href="{{ post.get_absolute_url }}" style="color: #3498db; text-decoration: none;">
                        {{ post.title }}
                    </a>
                    <span style="color: #7f8c8d; font-size: 0.9rem;">
                        ({{ post.published_date|date:"F j" }})
                    </span>
                </li>
                {% endfor %}
            </ul>
        </div>
        {% empty %}
        <p style="color: #7f8c8d; text-align: center; padding: 2rem;">No posts in archive.</p>
        {% endfor %}
    </section>
</div>
{% endblock %}
```

---

## 📚 **Day 4: Search & Filter Functionality**

### **Exercise 3.11: Create Search View**

**Add to `core/views.py`:**

```python
def search(request):
    """Search posts by title, content, or author"""
    query = request.GET.get('q', '')
    posts = Post.objects.filter(status='published')
    
    if query:
        posts = posts.filter(
            models.Q(title__icontains=query) |
            models.Q(content__icontains=query) |
            models.Q(author__icontains=query)
        )
    
    paginator = Paginator(posts, 6)
    page_number = request.GET.get('page', 1)
    posts_page = paginator.get_page(page_number)
    
    context = {
        'title': f'Search Results for "{query}"' if query else 'Search',
        'query': query,
        'posts': posts_page,
        'paginator': paginator,
    }
    
    return render(request, 'core/search.html', context)
```

**Add URL pattern:**

```python
path('search/', views.search, name='search'),
```

**Create `core/templates/core/search.html`:**

```html
{% extends 'core/base.html' %}

{% block title %}{{ title }}{% endblock %}

{% block content %}
<div class="container">
    <!-- Search Form -->
    <form method="get" action="{% url 'search' %}" 
          style="background: white; padding: 2rem; border-radius: 10px; margin-bottom: 2rem; box-shadow: 0 2px 5px rgba(0,0,0,0.1);">
        <div style="display: flex; gap: 1rem;">
            <input type="text" name="q" value="{{ query }}" 
                   placeholder="Search posts..." 
                   style="flex: 1; padding: 0.8rem; border: 1px solid #ddd; border-radius: 5px;">
            <button type="submit" class="btn">Search</button>
        </div>
    </form>
    
    <!-- Results -->
    {% if query %}
    <p style="color: #7f8c8d; margin-bottom: 1rem;">
        Found {{ posts.paginator.count }} result{% if posts.paginator.count != 1 %}s{% endif %} for "{{ query }}"
    </p>
    {% endif %}
    
    <section>
        {% for post in posts %}
        <article style="background: white; padding: 1.5rem; margin-bottom: 1rem; border-radius: 10px; box-shadow: 0 2px 5px rgba(0,0,0,0.1);">
            <h3 style="color: #3498db; margin-bottom: 0.5rem;">
                <a href="{{ post.get_absolute_url }}" style="color: #3498db; text-decoration: none;">
                    {{ post.title }}
                </a>
            </h3>
            <p style="color: #7f8c8d; font-size: 0.9rem;">{{ post.published_date|date:"F j, Y" }}</p>
            <p>{{ post.excerpt|truncatewords:30 }}</p>
            <a href="{{ post.get_absolute_url }}" class="btn">Read More</a>
        </article>
        {% empty %}
        <p style="color: #7f8c8d; text-align: center; padding: 2rem;">No posts found matching your search.</p>
        {% endfor %}
    </section>
    
    {% if query and paginator.num_pages > 1 %}
    {% include 'core/partials/pagination.html' with page_obj=posts %}
    {% endif %}
</div>
{% endblock %}
```

**Add search to navigation in `base.html`:**

```html
<!-- Add before nav ul -->
<form method="get" action="{% url 'search' %}" style="display: flex; gap: 0.5rem;">
    <input type="text" name="q" placeholder="Search..." style="padding: 0.5rem; border: none; border-radius: 3px;">
    <button type="submit" style="background: #3498db; color: white; border: none; padding: 0.5rem 1rem; border-radius: 3px; cursor: pointer;">🔍</button>
</form>
```

---

## 📚 **Day 5: Practice Project - Complete Blog System**

### **Exercise 3.12: Add All Features Together**

**Update navigation in `base.html`:**

```html
<nav>
    <ul>
        <li><a href="{% url 'home' %}">Home</a></li>
        <li><a href="{% url 'archive' %}">Archive</a></li>
        <li><a href="{% url 'about' %}">About</a></li>
        <li><a href="{% url 'contact' %}">Contact</a></li>
    </ul>
</nav>
```

**Add categories to home page:**

```python
def home(request):
    posts = Post.objects.filter(status='published')
    paginator = Paginator(posts, 6)
    page_number = request.GET.get('page', 1)
    posts_page = paginator.get_page(page_number)
    
    # Get categories with post counts
    categories = Category.objects.annotate(
        post_count=models.Count('posts', filter=models.Q(posts__status='published'))
    ).filter(post_count__gt=0)
    
    # Get popular tags
    tags = Tag.objects.filter(
        posts__status='published'
    ).annotate(
        post_count=models.Count('posts')
    ).order_by('-post_count')[:10]
    
    context = {
        'title': '🚀 My Awesome Django Blog',
        'message': 'Welcome to my personal blog!',
        'posts': posts_page,
        'paginator': paginator,
        'categories': categories,
        'tags': tags,
    }
    
    return render(request, 'core/home.html', context)
```

**Update home template to show sidebar:**

```html
<div class="container" style="display: grid; grid-template-columns: 1fr 300px; gap: 2rem;">
    <!-- Main Content -->
    <main>
        <!-- Posts list here -->
    </main>
    
    <!-- Sidebar -->
    <aside>
        <!-- Categories Widget -->
        <div style="background: white; padding: 1.5rem; border-radius: 10px; margin-bottom: 1.5rem; box-shadow: 0 2px 5px rgba(0,0,0,0.1);">
            <h3 style="color: #2c3e50; margin-bottom: 1rem;">Categories</h3>
            <ul style="list-style: none;">
                {% for category in categories %}
                <li style="padding: 0.5rem 0; border-bottom: 1px solid #eee;">
                    <a href="{% url 'category_posts' category.slug %}" style="color: #3498db; text-decoration: none;">
                        {{ category.name }}
                    </a>
                    <span style="color: #7f8c8d;">({{ category.post_count }})</span>
                </li>
                {% endfor %}
            </ul>
        </div>
        
        <!-- Tags Widget -->
        <div style="background: white; padding: 1.5rem; border-radius: 10px; margin-bottom: 1.5rem; box-shadow: 0 2px 5px rgba(0,0,0,0.1);">
            <h3 style="color: #2c3e50; margin-bottom: 1rem;">Popular Tags</h3>
            <div style="display: flex; flex-wrap: wrap; gap: 0.5rem;">
                {% for tag in tags %}
                <a href="{% url 'tag_posts' tag.slug %}" 
                   style="background: #e8f4fd; color: #2980b9; padding: 0.3rem 0.8rem; border-radius: 20px; text-decoration: none; font-size: 0.85rem;">
                   #{{ tag.name }}
                </a>
                {% endfor %}
            </div>
        </div>
    </aside>
</div>
```

---

## ✅ **Week 3 Checklist**

- [ ] Created post detail view with URL parameters
- [ ] Implemented pagination for posts
- [ ] Created category and tag archive pages
- [ ] Built search functionality
- [ ] Added comment system
- [ ] Created archive view grouped by year
- [ ] Handled 404 errors gracefully
- [ ] Added related posts feature
- [ ] Implemented social sharing buttons
- [ ] Built responsive sidebar with widgets

---

## 🎯 **Week 3 Challenges**

### **Challenge 1: Author Archive**
Create an author archive page showing all posts by a specific author.

### **Challenge 2: Advanced Search**
Add filters for date range, category, and tags in the search view.

### **Challenge 3: RSS Feed**
Create an RSS feed for the blog posts.

---

## 📖 **Resources**

- [Django Class-Based Views](https://docs.djangoproject.com/en/stable/topics/http/class-based-views/)
- [Django Pagination](https://docs.djangoproject.com/en/stable/topics/pagination/)
- [Django Forms](https://docs.djangoproject.com/en/stable/topics/forms/)

---

**Next Week:** Forms, User Authentication, and File Uploads! 📝
