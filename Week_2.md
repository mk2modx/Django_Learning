# 🎓 Week 2: Models, Databases & Django Admin

**Goal:** Master Django's ORM, create database models, run migrations, and customize the admin interface.

---

## 📋 **Learning Objectives**

By the end of Week 2, you will be able to:
- ✅ Create Django models with various field types
- ✅ Define model relationships (ForeignKey, ManyToMany, OneToOne)
- ✅ Run migrations and understand the database schema
- ✅ Query the database using Django ORM
- ✅ Customize Django admin interface
- ✅ Follow model design best practices

---

## 📚 **Day 1: Introduction to Models**

### **Concept: What is a Model?**

A model is a Python class that represents a database table. Django's ORM (Object-Relational Mapper) translates Python code into SQL queries.

**Python Model → Database Table**

---

### **Exercise 2.1: Create Your First Model**

**Step 1:** Open `core/models.py` and create a Blog Post model:

```python
from django.db import models
from django.utils import timezone

class Post(models.Model):
    """Blog post model"""
    
    # Field choices
    STATUS_CHOICES = [
        ('draft', 'Draft'),
        ('published', 'Published'),
        ('archived', 'Archived'),
    ]
    
    # Fields
    title = models.CharField(
        max_length=200,
        help_text='Post title (max 200 characters)'
    )
    slug = models.SlugField(
        unique=True,
        help_text='URL-friendly version of title'
    )
    content = models.TextField(
        help_text='Main content of the post'
    )
    excerpt = models.CharField(
        max_length=500,
        blank=True,
        help_text='Short description for listings'
    )
    author = models.CharField(
        max_length=100,
        help_text='Author name'
    )
    published_date = models.DateTimeField(
        default=timezone.now,
        help_text='When the post was published'
    )
    status = models.CharField(
        max_length=10,
        choices=STATUS_CHOICES,
        default='draft',
        help_text='Publication status'
    )
    views = models.PositiveIntegerField(
        default=0,
        help_text='Number of views'
    )
    
    # Meta options
    class Meta:
        ordering = ['-published_date']
        verbose_name = 'Post'
        verbose_name_plural = 'Posts'
        indexes = [
            models.Index(fields=['-published_date']),
            models.Index(fields=['status']),
        ]
    
    # String representation
    def __str__(self):
        return self.title
    
    # Model methods
    def is_published(self):
        return self.status == 'published'
    
    def increment_views(self):
        self.views += 1
        self.save(update_fields=['views'])
    
    def get_absolute_url(self):
        from django.urls import reverse
        return reverse('post_detail', kwargs={'pk': self.pk})
```

---

### **Exercise 2.2: Create a Category Model**

```python
class Category(models.Model):
    """Blog category model"""
    
    name = models.CharField(max_length=100, unique=True)
    slug = models.SlugField(unique=True)
    description = models.TextField(blank=True)
    created_at = models.DateTimeField(auto_now_add=True)
    
    class Meta:
        ordering = ['name']
        verbose_name = 'Category'
        verbose_name_plural = 'Categories'
    
    def __str__(self):
        return self.name
    
    def post_count(self):
        return self.posts.all().count()
```

---

### **Exercise 2.3: Create a Tag Model**

```python
class Tag(models.Model):
    """Blog tag model"""
    
    name = models.CharField(max_length=50, unique=True)
    slug = models.SlugField(unique=True)
    
    class Meta:
        ordering = ['name']
    
    def __str__(self):
        return self.name
```

---

### **Exercise 2.4: Add Relationships to Post Model**

```python
class Post(models.Model):
    # ...existing fields...
    
    # Relationships
    category = models.ForeignKey(
        Category,
        on_delete=models.SET_NULL,
        null=True,
        blank=True,
        related_name='posts',
        help_text='Post category'
    )
    tags = models.ManyToManyField(
        Tag,
        blank=True,
        related_name='posts',
        help_text='Post tags'
    )
    
    # ...rest of the model...
```

---

### **Understanding Field Types**

| Field Type | Use Case | Example |
|-----------|----------|---------|
| `CharField` | Short text | `title = models.CharField(max_length=200)` |
| `TextField` | Long text | `content = models.TextField()` |
| `IntegerField` | Whole numbers | `age = models.IntegerField()` |
| `BooleanField` | True/False | `is_active = models.BooleanField()` |
| `DateTimeField` | Date & time | `created = models.DateTimeField()` |
| `EmailField` | Email addresses | `email = models.EmailField()` |
| `URLField` | URLs | `website = models.URLField()` |
| `SlugField` | URL-friendly strings | `slug = models.SlugField()` |
| `FileField` | File uploads | `avatar = models.FileField()` |
| `ImageField` | Image uploads | `photo = models.ImageField()` |
| `DecimalField` | Precise decimals | `price = models.DecimalField()` |

---

### **Understanding Field Options**

```python
# Required options
models.CharField(max_length=100)  # max_length is required

# Common options
models.CharField(
    max_length=100,
    unique=True,           # Must be unique
    null=False,            # Can't be NULL in DB
    blank=True,            # Can be empty in forms
    default='value',       # Default value
    help_text='Help info', # Form help text
    verbose_name='Name',   # Human-readable name
    db_index=True,         # Create database index
    choices=CHOICES,       # Limited options
)
```

---

## 📚 **Day 2: Migrations & Database**

### **Concept: What are Migrations?**

Migrations are Django's way of applying changes to your models into the database schema. They're version control for your database.

---

### **Exercise 2.5: Create Migrations**

**Step 1:** Create migrations for your models:

```bash
python manage.py makemigrations core
```

**Output:**
```
Migrations for 'core':
  core/migrations/0001_initial.py
    - Create model Category
    - Create model Tag
    - Create model Post
    - Add field category to post
    - Add field tags to post
```

**Step 2:** Apply migrations to database:

```bash
python manage.py migrate
```

**Output:**
```
Operations to perform:
  Apply all migrations: admin, auth, contenttypes, core, sessions
Running migrations:
  Applying core.0001_initial... OK
```

**Step 3:** Check migration status:

```bash
python manage.py showmigrations
```

---

### **Exercise 2.6: Inspect Migration Files**

Look at `core/migrations/0001_initial.py`:

```python
from django.db import migrations, models
import django.db.models.deletion
import django.utils.timezone

class Migration(migrations.Migration):

    initial = True

    dependencies = [
    ]

    operations = [
        migrations.CreateModel(
            name='Category',
            fields=[
                ('id', models.BigAutoField(auto_created=True, primary_key=True, serialize=False, verbose_name='ID')),
                ('name', models.CharField(max_length=100, unique=True)),
                ('slug', models.SlugField(unique=True)),
                ('description', models.TextField(blank=True)),
                ('created_at', models.DateTimeField(auto_now_add=True)),
            ],
            options={
                'ordering': ['name'],
                'verbose_name': 'Category',
                'verbose_name_plural': 'Categories',
            },
        ),
        # ... more models ...
    ]
```

---

### **Exercise 2.7: Django Shell Practice**

**Start the Django shell:**

```bash
python manage.py shell
```

**Create data:**

```python
# Import models
from core.models import Post, Category, Tag

# Create a category
tech = Category.objects.create(
    name='Technology',
    slug='technology',
    description='Tech-related posts'
)

# Create tags
python_tag = Tag.objects.create(name='Python', slug='python')
django_tag = Tag.objects.create(name='Django', slug='django')

# Create a post
post = Post.objects.create(
    title='My First Django Post',
    slug='my-first-django-post',
    content='This is the content of my first post...',
    excerpt='A brief introduction to Django...',
    author='John Doe',
    category=tech,
    status='published'
)

# Add tags to post
post.tags.add(python_tag, django_tag)

# Save and verify
post.save()
print(f"Created post: {post.title}")
```

**Exit shell:**

```python
exit()
```

---

### **Exercise 2.8: Database Queries**

```python
from core.models import Post, Category, Tag

# Create multiple posts
for i in range(5):
    Post.objects.create(
        title=f'Post {i+1}',
        slug=f'post-{i+1}',
        content=f'Content for post {i+1}',
        author='John Doe',
        status='published'
    )
```

---

## 📚 **Day 3: Django ORM Queries**

### **Concept: QuerySet API**

Django's ORM provides a powerful API for querying the database using Python instead of SQL.

---

### **Exercise 2.9: Basic Queries**

**In Django shell:**

```python
from core.models import Post

# Get all posts
all_posts = Post.objects.all()
print(f"All posts: {all_posts.count()}")

# Get specific post by ID
post = Post.objects.get(id=1)
print(f"Post: {post.title}")

# Filter posts
published_posts = Post.objects.filter(status='published')
print(f"Published posts: {published_posts.count()}")

# Filter with multiple conditions
tech_posts = Post.objects.filter(
    status='published',
    category__name='Technology'
)

# Filter with OR
recent_or_draft = Post.objects.filter(
    status='published'
).filter(
    published_date__year=2024
)

# Exclude
not_draft = Post.objects.exclude(status='draft')

# Ordering
latest_posts = Post.objects.order_by('-published_date')
oldest_posts = Post.objects.order_by('published_date')

# Limit results
first_5 = Post.objects.all()[:5]

# Case insensitive search
title_search = Post.objects.filter(title__icontains='django')

# Startswith, endswith
starts_with = Post.objects.filter(title__startswith='My')
ends_with = Post.objects.filter(title__endswith='Post')
```

---

### **Exercise 2.10: Query Optimization**

```python
from django.db import connection
from django.db.models import Count, Avg, Sum

# Enable query logging
from django.conf import settings
settings.DEBUG = True

# Basic query (N+1 problem)
for post in Post.objects.all():
    print(post.category.name)  # Query for each post!

# Optimized with select_related (for ForeignKey)
for post in Post.objects.select_related('category').all():
    print(post.category.name)  # Only 1 query!

# Optimized with prefetch_related (for ManyToMany)
for post in Post.objects.prefetch_related('tags').all():
    for tag in post.tags.all():
        print(tag.name)  # Only 2 queries!

# Aggregate functions
total_posts = Post.objects.count()
avg_views = Post.objects.aggregate(Avg('views'))
total_views = Post.objects.aggregate(Sum('views'))

# Annotations
posts_with_tag_count = Post.objects.annotate(
    tag_count=Count('tags')
)

for post in posts_with_tag_count:
    print(f"{post.title}: {post.tag_count} tags")

# Check queries executed
print(f"Queries executed: {len(connection.queries)}")
```

---

### **Exercise 2.11: Complex Queries**

```python
from django.db.models import Q
from django.utils import timezone
from datetime import timedelta

# Q objects for complex queries
# Posts that are published OR have more than 100 views
complex_query = Post.objects.filter(
    Q(status='published') | Q(views__gt=100)
)

# Posts published in last 7 days
seven_days_ago = timezone.now() - timedelta(days=7)
recent_posts = Post.objects.filter(
    published_date__gte=seven_days_ago
)

# Posts with specific tags
posts_with_python = Post.objects.filter(tags__name='Python')
posts_with_python_and_django = Post.objects.filter(
    tags__name='Python'
).filter(
    tags__name='Django'
)

# Distinct
posts = Post.objects.filter(tags__name='Python').distinct()

# Exists
has_published = Post.objects.filter(status='published').exists()

# Update multiple
Post.objects.filter(status='draft').update(views=0)

# Delete
Post.objects.filter(title__icontains='test').delete()
```

---

### **Query Methods Reference**

| Method | SQL Equivalent | Example |
|--------|---------------|---------|
| `all()` | SELECT * | `Post.objects.all()` |
| `get()` | SELECT * WHERE | `Post.objects.get(id=1)` |
| `filter()` | SELECT * WHERE | `Post.objects.filter(status='published')` |
| `exclude()` | SELECT * WHERE NOT | `Post.objects.exclude(status='draft')` |
| `order_by()` | ORDER BY | `Post.objects.order_by('-date')` |
| `values()` | SELECT cols | `Post.objects.values('title')` |
| `count()` | COUNT(*) | `Post.objects.count()` |
| `first()` | LIMIT 1 | `Post.objects.first()` |
| `last()` | ORDER BY id DESC LIMIT 1 | `Post.objects.last()` |
| `exists()` | EXISTS | `Post.objects.exists()` |
| `update()` | UPDATE | `Post.objects.all().update(status='draft')` |
| `delete()` | DELETE | `Post.objects.all().delete()` |

---

## 📚 **Day 4: Django Admin**

### **Concept: Django Admin Interface**

Django admin is a powerful built-in CMS (Content Management System) that automatically generates interfaces for managing your models.

---

### **Exercise 2.12: Register Models**

**Open `core/admin.py`:**

```python
from django.contrib import admin
from .models import Post, Category, Tag

# Simple registration
admin.site.register(Category)
admin.site.register(Tag)
```

**Visit admin:** `http://127.0.0.1:8000/admin/`

---

### **Exercise 2.13: Customize Admin Display**

```python
from django.contrib import admin
from .models import Post, Category, Tag

@admin.register(Post)
class PostAdmin(admin.ModelAdmin):
    """Customized Post admin"""
    
    # Fields displayed in list view
    list_display = ['title', 'author', 'category', 'status', 'views', 'published_date']
    
    # Make fields clickable/filterable
    list_display_links = ['title']
    
    # Filters on right sidebar
    list_filter = ['status', 'category', 'published_date']
    
    # Search functionality
    search_fields = ['title', 'content', 'author']
    
    # Date hierarchy
    date_hierarchy = 'published_date'
    
    # Fields in edit form (ordered)
    ordering = ['-published_date']
    
    # Raw ID widgets for large datasets
    raw_id_fields = ['category']
    
    # Readonly fields
    readonly_fields = ['views', 'published_date']
    
    # Fieldsets organize fields into collapsible sections
    fieldsets = (
        ('Basic Information', {
            'fields': ('title', 'slug', 'excerpt')
        }),
        ('Content', {
            'fields': ('content',)
        }),
        ('Metadata', {
            'fields': ('author', 'category', 'tags'),
            'classes': ('collapse',)
        }),
        ('Publication', {
            'fields': ('status', 'published_date'),
            'classes': ('collapse',)
        }),
    )
    
    # Custom actions
    actions = ['make_published', 'make_draft', 'reset_views']
    
    def make_published(self, request, queryset):
        """Set selected posts to published"""
        updated = queryset.update(status='published')
        self.message_user(request, f'{updated} posts set to published.')
    
    def make_draft(self, request, queryset):
        """Set selected posts to draft"""
        updated = queryset.update(status='draft')
        self.message_user(request, f'{updated} posts set to draft.')
    
    def reset_views(self, request, queryset):
        """Reset view count for selected posts"""
        updated = queryset.update(views=0)
        self.message_user(request, f'{updated} posts had views reset.')
    
    # Custom methods for list_display
    def status_badge(self, obj):
        """Display status as colored badge"""
        status_colors = {
            'published': '#27ae60',
            'draft': '#f39c12',
            'archived': '#7f8c8d',
        }
        color = status_colors.get(obj.status, '#7f8c8d')
        return f'<span style="background:{color};color:white;padding:2px 8px;border-radius:3px;">{obj.status}</span>'
    status_badge.allow_tags = True
    status_badge.short_description = 'Status'
    
    # Add to list_display
    list_display = ['title', 'author', 'category', 'status_badge', 'views', 'published_date']
```

---

### **Exercise 2.14: Customize Category Admin**

```python
@admin.register(Category)
class CategoryAdmin(admin.ModelAdmin):
    """Category admin with post count"""
    
    list_display = ['name', 'post_count', 'created_at']
    search_fields = ['name', 'description']
    prepopulated_fields = {'slug': ('name',)}
    
    def post_count(self, obj):
        """Show number of posts in category"""
        return obj.posts.count()
    post_count.short_description = 'Posts'
    post_count.admin_order_field = 'posts__count'
```

---

### **Exercise 2.15: Customize Tag Admin**

```python
@admin.register(Tag)
class TagAdmin(admin.ModelAdmin):
    """Tag admin with inline post editing"""
    
    list_display = ['name', 'post_count']
    search_fields = ['name']
    prepopulated_fields = {'slug': ('name',)}
    
    def post_count(self, obj):
        return obj.posts.count()
    post_count.short_description = 'Posts'
```

---

### **Exercise 2.16: Inline Admin**

```python
from django.contrib import admin
from django.contrib.admin import TabularInline, StackedInline
from .models import Post, Category, Tag

class TagInline(TabularInline):
    """Inline tag editor for posts"""
    model = Post.tags.through  # ManyToMany through model
    extra = 0
    can_delete = True

class PostAdmin(admin.ModelAdmin):
    # ...existing code...
    
    inlines = [TagInline]
    
    # ...rest of code...
```

---

### **Exercise 2.17: Create Superuser**

```bash
python manage.py createsuperuser
```

**Follow prompts:**
- Username: `admin`
- Email: `admin@example.com`
- Password: `your_secure_password`

**Login to admin:** `http://127.0.0.1:8000/admin/`

---

### **Admin Best Practices**

```python
# ✅ GOOD: Organized, documented, efficient
@admin.register(Post)
class PostAdmin(admin.ModelAdmin):
    """Post administration"""
    list_display = ['title', 'status_badge', 'author']
    list_filter = ['status', 'category']
    search_fields = ['title', 'content']
    prepopulated_fields = {'slug': ('title',)}
    
    def save_model(self, request, obj, form, change):
        """Auto-generate slug if empty"""
        if not obj.slug:
            from django.utils.text import slugify
            obj.slug = slugify(obj.title)
        super().save_model(request, obj, form, change)

# ❌ BAD: Too many fields, no organization
@admin.register(Post)
class PostAdmin(admin.ModelAdmin):
    list_display = ['id', 'title', 'slug', 'content', 'author', 
                   'category', 'status', 'views', 'published_date']
    # No filters, no search, no fieldsets
```

---

## 📚 **Day 5: Practice Project - Blog Management System**

### **Exercise 2.18: Complete Blog Setup**

**Add more models to `core/models.py`:**

```python
class Comment(models.Model):
    """Comment on a blog post"""
    
    post = models.ForeignKey(
        Post,
        on_delete=models.CASCADE,
        related_name='comments'
    )
    author_name = models.CharField(max_length=100)
    author_email = models.EmailField()
    content = models.TextField()
    created_at = models.DateTimeField(auto_now_add=True)
    is_approved = models.BooleanField(default=False)
    parent = models.ForeignKey(
        'self',
        on_delete=models.CASCADE,
        null=True,
        blank=True,
        related_name='replies'
    )
    
    class Meta:
        ordering = ['created_at']
        indexes = [
            models.Index(fields=['post', '-created_at']),
        ]
    
    def __str__(self):
        return f'Comment by {self.author_name} on {self.post.title}'
    
    def approve(self):
        self.is_approved = True
        self.save(update_fields=['is_approved'])

class NewsletterSubscription(models.Model):
    """Newsletter subscriber"""
    
    email = models.EmailField(unique=True)
    subscribed_at = models.DateTimeField(auto_now_add=True)
    is_active = models.BooleanField(default=True)
    
    class Meta:
        verbose_name = 'Newsletter Subscription'
        verbose_name_plural = 'Newsletter Subscriptions'
    
    def __str__(self):
        return self.email
```

**Update `core/admin.py`:**

```python
@admin.register(Comment)
class CommentAdmin(admin.ModelAdmin):
    """Comment administration"""
    
    list_display = ['author_name', 'post', 'created_at', 'is_approved']
    list_filter = ['is_approved', 'created_at']
    search_fields = ['author_name', 'content']
    list_editable = ['is_approved']
    date_hierarchy = 'created_at'
    raw_id_fields = ['post', 'parent']
    
    actions = ['approve_comments', 'reject_comments']
    
    def approve_comments(self, request, queryset):
        updated = queryset.update(is_approved=True)
        self.message_user(request, f'{updated} comments approved.')
    
    def reject_comments(self, request, queryset):
        updated = queryset.update(is_approved=False)
        self.message_user(request, f'{updated} comments rejected.')

@admin.register(NewsletterSubscription)
class NewsletterSubscriptionAdmin(admin.ModelAdmin):
    """Newsletter subscription administration"""
    
    list_display = ['email', 'subscribed_at', 'is_active']
    list_filter = ['is_active', 'subscribed_at']
    search_fields = ['email']
    date_hierarchy = 'subscribed_at'
    
    actions = ['activate_subscriptions', 'deactivate_subscriptions']
    
    def activate_subscriptions(self, request, queryset):
        updated = queryset.update(is_active=True)
        self.message_user(request, f'{updated} subscriptions activated.')
    
    def deactivate_subscriptions(self, request, queryset):
        updated = queryset.update(is_active=False)
        self.message_user(request, f'{updated} subscriptions deactivated.')
```

**Create migrations:**

```bash
python manage.py makemigrations core
python manage.py migrate
```

---

### **Exercise 2.19: Add Sample Data**

**Create `core/management/commands/seeding_data.py`:**

```python
from django.core.management.base import BaseCommand
from core.models import Category, Tag, Post, Comment
from django.utils import timezone
from datetime import timedelta
import random

class Command(BaseCommand):
    help = 'Seed database with sample data'
    
    def handle(self, *args, **kwargs):
        # Create categories
        categories = [
            ('Technology', 'technology', 'Tech-related posts'),
            ('Programming', 'programming', 'Programming tutorials'),
            ('Django', 'django', 'Django framework posts'),
            ('Python', 'python', 'Python programming'),
        ]
        
        for name, slug, desc in categories:
            Category.objects.get_or_create(name=name, slug=slug, description=desc)
        
        # Create tags
        tags = ['Django', 'Python', 'Web Development', 'Tutorial', 'Beginner', 'Advanced']
        for tag_name in tags:
            Tag.objects.get_or_create(name=tag_name, slug=tag_name.lower().replace(' ', '-'))
        
        # Create posts
        categories_list = list(Category.objects.all())
        tags_list = list(Tag.objects.all())
        
        for i in range(20):
            post = Post.objects.create(
                title=f'Sample Post {i+1}',
                slug=f'sample-post-{i+1}',
                content=f'This is the content of sample post {i+1}. Lorem ipsum dolor sit amet...',
                excerpt=f'Short description for post {i+1}',
                author='Sample Author',
                category=random.choice(categories_list),
                status=random.choice(['published', 'draft', 'published']),
                published_date=timezone.now() - timedelta(days=random.randint(0, 365)),
                views=random.randint(0, 1000)
            )
            
            # Add random tags
            post.tags.add(*random.sample(tags_list, random.randint(1, 3)))
            
            # Create comments
            for j in range(random.randint(0, 5)):
                Comment.objects.create(
                    post=post,
                    author_name=f'Commenter {j+1}',
                    author_email=f'commenter{j+1}@example.com',
                    content=f'This is comment {j+1} on post {i+1}',
                    is_approved=random.choice([True, True, False])
                )
        
        self.stdout.write(self.style.SUCCESS('Successfully seeded database!'))
```

**Run the command:**

```bash
python manage.py seeding_data
```

---

## ✅ **Week 2 Checklist**

- [ ] Created Post, Category, Tag, Comment models
- [ ] Defined model relationships (ForeignKey, ManyToMany)
- [ ] Ran makemigrations and migrate
- [ ] Practiced Django shell queries
- [ ] Learned ORM query methods (filter, exclude, order_by, etc.)
- [ ] Registered models in admin
- [ ] Customized admin with list_display, filters, search
- [ ] Created admin actions
- [ ] Added sample data to database
- [ ] Understood N+1 query problem and solutions

---

## 🎯 **Week 2 Challenges**

### **Challenge 1: Author Model**
Create an Author model with OneToOne relationship to Django's User model.

### **Challenge 2: Custom Manager**
Create a custom manager for Post model with `published()` method.

### **Challenge 3: Admin Customization**
Add a custom admin dashboard with charts showing post statistics.

---

## 📖 **Resources**

- [Django Models Documentation](https://docs.djangoproject.com/en/stable/topics/db/models/)
- [Django ORM Documentation](https://docs.djangoproject.com/en/stable/topics/db/queries/)
- [Django Admin Documentation](https://docs.djangoproject.com/en/stable/ref/contrib/admin/)

---

**Next Week:** Dynamic Content, Detail Views, and Pagination! 📄
