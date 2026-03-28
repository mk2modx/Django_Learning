# 🎓 Week 4: Forms, User Authentication & File Uploads

**Goal:** Master Django forms, implement user authentication, handle file uploads, and build secure, interactive features.

---

## 📋 **Learning Objectives**

By the end of Week 4, you will be able to:
- ✅ Create Django forms (ModelForms and regular Forms)
- ✅ Implement user registration and login
- ✅ Handle file and image uploads
- ✅ Validate form data
- ✅ Protect views with authentication
- ✅ Customize user profiles

---

## 📚 **Day 1: Django Forms**

### **Concept: Django Forms**

Django forms handle HTML form generation, validation, and data processing. They provide a clean way to handle user input.

---

### **Exercise 4.1: Create a Contact Form**

**Step 1:** Create `core/forms.py`:

```python
from django import forms
from django.core.mail import send_mail
from django.conf import settings

class ContactForm(forms.Form):
    """Contact form for the website"""
    
    name = forms.CharField(
        max_length=100,
        widget=forms.TextInput(
            attrs={
                'class': 'form-control',
                'placeholder': 'Your Name',
                'required': True
            }
        )
    )
    
    email = forms.EmailField(
        widget=forms.EmailInput(
            attrs={
                'class': 'form-control',
                'placeholder': 'Your Email',
                'required': True
            }
        )
    )
    
    subject = forms.CharField(
        max_length=200,
        widget=forms.TextInput(
            attrs={
                'class': 'form-control',
                'placeholder': 'Subject',
                'required': True
            }
        )
    )
    
    message = forms.CharField(
        widget=forms.Textarea(
            attrs={
                'class': 'form-control',
                'placeholder': 'Your Message',
                'rows': 5,
                'required': True
            }
        )
    )
    
    def clean_email(self):
        """Custom validation for email"""
        email = self.cleaned_data['email']
        # You can add custom validation here
        return email.lower()
    
    def clean_message(self):
        """Validate message length"""
        message = self.cleaned_data['message']
        if len(message) < 10:
            raise forms.ValidationError("Message must be at least 10 characters long.")
        return message
```

---

### **Exercise 4.2: Create Contact View**

**Add to `core/views.py`:**

```python
from .forms import ContactForm

def contact(request):
    """Contact page with form"""
    
    if request.method == 'POST':
        form = ContactForm(request.POST)
        if form.is_valid():
            # Process the form data
            name = form.cleaned_data['name']
            email = form.cleaned_data['email']
            subject = form.cleaned_data['subject']
            message = form.cleaned_data['message']
            
            # Send email (optional)
            send_mail(
                subject=f'Contact Form: {subject}',
                message=f'From: {name} ({email})\n\n{message}',
                from_email=settings.DEFAULT_FROM_EMAIL,
                recipient_list=[settings.ADMIN_EMAIL],
                fail_silently=False,
            )
            
            messages.success(request, f'Thanks {name}! Your message has been sent.')
            return redirect('contact')
    else:
        form = ContactForm()
    
    context = {
        'title': 'Contact Us',
        'form': form,
    }
    
    return render(request, 'core/contact.html', context)
```

---

### **Exercise 4.3: Create Contact Template**

**Update `core/templates/core/contact.html`:**

```html
{% extends 'core/base.html' %}

{% block title %}{{ title }}{% endblock %}

{% block content %}
<div class="container" style="max-width: 600px; margin: 0 auto;">
    <header style="background: white; padding: 2rem; border-radius: 10px; margin-bottom: 2rem; box-shadow: 0 2px 5px rgba(0,0,0,0.1);">
        <h1 style="color: #2c3e50; margin-bottom: 1rem;">{{ title }}</h1>
        <p style="color: #555;">We'd love to hear from you! Send us a message.</p>
    </header>
    
    <form method="post" style="background: white; padding: 2rem; border-radius: 10px; box-shadow: 0 2px 5px rgba(0,0,0,0.1);">
        {% csrf_token %}
        
        {% if form.non_field_errors %}
        <div style="background: #fee; padding: 1rem; border-radius: 5px; margin-bottom: 1rem; border: 1px solid #fcc;">
            {% for error in form.non_field_errors %}
            <p>{{ error }}</p>
            {% endfor %}
        </div>
        {% endif %}
        
        <!-- Name Field -->
        <div style="margin-bottom: 1.5rem;">
            <label for="{{ form.name.id_for_label }}" style="display: block; margin-bottom: 0.5rem; color: #2c3e50;">Name *</label>
            {{ form.name }}
            {% if form.name.errors %}
            <div style="color: #e74c3c; font-size: 0.9rem; margin-top: 0.3rem;">
                {{ form.name.errors }}
            </div>
            {% endif %}
        </div>
        
        <!-- Email Field -->
        <div style="margin-bottom: 1.5rem;">
            <label for="{{ form.email.id_for_label }}" style="display: block; margin-bottom: 0.5rem; color: #2c3e50;">Email *</label>
            {{ form.email }}
            {% if form.email.errors %}
            <div style="color: #e74c3c; font-size: 0.9rem; margin-top: 0.3rem;">
                {{ form.email.errors }}
            </div>
            {% endif %}
        </div>
        
        <!-- Subject Field -->
        <div style="margin-bottom: 1.5rem;">
            <label for="{{ form.subject.id_for_label }}" style="display: block; margin-bottom: 0.5rem; color: #2c3e50;">Subject *</label>
            {{ form.subject }}
            {% if form.subject.errors %}
            <div style="color: #e74c3c; font-size: 0.9rem; margin-top: 0.3rem;">
                {{ form.subject.errors }}
            </div>
            {% endif %}
        </div>
        
        <!-- Message Field -->
        <div style="margin-bottom: 1.5rem;">
            <label for="{{ form.message.id_for_label }}" style="display: block; margin-bottom: 0.5rem; color: #2c3e50;">Message *</label>
            {{ form.message }}
            {% if form.message.errors %}
            <div style="color: #e74c3c; font-size: 0.9rem; margin-top: 0.3rem;">
                {{ form.message.errors }}
            </div>
            {% endif %}
        </div>
        
        <button type="submit" style="background: #3498db; color: white; padding: 0.8rem 2rem; border: none; border-radius: 5px; cursor: pointer; font-size: 1rem;">
            Send Message
        </button>
    </form>
</div>
{% endblock %}
```

---

## 📚 **Day 2: ModelForms**

### **Concept: ModelForms**

ModelForms automatically create forms from Django models, saving you from defining each field manually.

---

### **Exercise 4.4: Create PostForm**

**Add to `core/forms.py`:**

```python
from django.contrib.auth.models import User
from .models import Post, Category, Tag, Comment

class PostForm(forms.ModelForm):
    """Form for creating/editing posts"""
    
    class Meta:
        model = Post
        fields = ['title', 'slug', 'content', 'excerpt', 'author', 'category', 'tags', 'status']
        widgets = {
            'title': forms.TextInput(attrs={'class': 'form-control', 'placeholder': 'Post Title'}),
            'slug': forms.TextInput(attrs={'class': 'form-control', 'placeholder': 'post-title'}),
            'content': forms.Textarea(attrs={'class': 'form-control', 'rows': 10}),
            'excerpt': forms.TextInput(attrs={'class': 'form-control', 'placeholder': 'Short description'}),
            'author': forms.TextInput(attrs={'class': 'form-control', 'placeholder': 'Author Name'}),
            'category': forms.Select(attrs={'class': 'form-control'}),
            'status': forms.Select(attrs={'class': 'form-control'}),
        }
        help_texts = {
            'slug': 'URL-friendly version of the title (auto-generated)',
            'excerpt': 'Brief summary for listings',
        }
    
    def clean_slug(self):
        """Auto-generate slug from title if empty"""
        slug = self.cleaned_data['slug']
        title = self.cleaned_data.get('title')
        
        if not slug and title:
            from django.utils.text import slugify
            slug = slugify(title)
        
        return slug

class CommentForm(forms.ModelForm):
    """Form for adding comments"""
    
    class Meta:
        model = Comment
        fields = ['author_name', 'author_email', 'content']
        widgets = {
            'author_name': forms.TextInput(attrs={'class': 'form-control', 'placeholder': 'Your Name'}),
            'author_email': forms.EmailInput(attrs={'class': 'form-control', 'placeholder': 'Your Email'}),
            'content': forms.Textarea(attrs={'class': 'form-control', 'rows': 4, 'placeholder': 'Your Comment'}),
        }

class NewsletterForm(forms.Form):
    """Newsletter subscription form"""
    
    email = forms.EmailField(
        widget=forms.EmailInput(
            attrs={
                'class': 'form-control',
                'placeholder': 'Enter your email',
                'required': True
            }
        )
    )
```

---

### **Exercise 4.5: Create Post Creation View**

**Add to `core/views.py`:**

```python
from django.contrib.auth.decorators import login_required
from .forms import PostForm

@login_required
def create_post(request):
    """Create a new post (requires login)"""
    
    if request.method == 'POST':
        form = PostForm(request.POST)
        if form.is_valid():
            post = form.save(commit=False)
            post.author = request.user.get_full_name()  # Or use a separate Author model
            post.save()
            
            messages.success(request, 'Post created successfully!')
            return redirect('post_detail', pk=post.pk)
    else:
        form = PostForm()
    
    context = {
        'title': 'Create New Post',
        'form': form,
    }
    
    return render(request, 'core/create_post.html', context)
```

**Add URL pattern:**

```python
path('posts/create/', views.create_post, name='create_post'),
```

**Create `core/templates/core/create_post.html`:**

```html
{% extends 'core/base.html' %}

{% block title %}{{ title }}{% endblock %}

{% block content %}
<div class="container" style="max-width: 800px; margin: 0 auto;">
    <header style="background: white; padding: 2rem; border-radius: 10px; margin-bottom: 2rem; box-shadow: 0 2px 5px rgba(0,0,0,0.1);">
        <h1 style="color: #2c3e50; margin-bottom: 1rem;">{{ title }}</h1>
        <p style="color: #555;">Create a new blog post</p>
    </header>
    
    <form method="post" enctype="multipart/form-data" 
          style="background: white; padding: 2rem; border-radius: 10px; box-shadow: 0 2px 5px rgba(0,0,0,0.1);">
        {% csrf_token %}
        
        {% if form.non_field_errors %}
        <div style="background: #fee; padding: 1rem; border-radius: 5px; margin-bottom: 1rem;">
            {{ form.non_field_errors }}
        </div>
        {% endif %}
        
        {% for field in form %}
        <div style="margin-bottom: 1.5rem;">
            <label for="{{ field.id_for_label }}" style="display: block; margin-bottom: 0.5rem; color: #2c3e50;">
                {{ field.label }}
                {% if field.field.required %}<span style="color: #e74c3c;">*</span>{% endif %}
            </label>
            {{ field }}
            
            {% if field.help_text %}
            <small style="color: #7f8c8d;">{{ field.help_text }}</small>
            {% endif %}
            
            {% if field.errors %}
            <div style="color: #e74c3c; font-size: 0.9rem; margin-top: 0.3rem;">
                {{ field.errors }}
            </div>
            {% endif %}
        </div>
        {% endfor %}
        
        <div style="display: flex; gap: 1rem;">
            <button type="submit" style="background: #3498db; color: white; padding: 0.8rem 2rem; border: none; border-radius: 5px; cursor: pointer;">
                Create Post
            </button>
            <a href="{% url 'home' %}" style="background: #95a5a6; color: white; padding: 0.8rem 2rem; border-radius: 5px; text-decoration: none; display: flex; align-items: center;">
                Cancel
            </a>
        </div>
    </form>
</div>
{% endblock %}
```

---

## 📚 **Day 3: User Authentication**

### **Concept: Django Authentication**

Django provides built-in authentication system for user registration, login, logout, and password management.

---

### **Exercise 4.6: Configure Authentication**

**Update `settings.py`:**

```python
INSTALLED_APPS = [
    # ... other apps ...
    'django.contrib.auth',
    'django.contrib.contenttypes',
    'django.contrib.sessions',
    'django.contrib.messages',
]

# Authentication
AUTH_USER_MODEL = 'auth.User'  # Default Django user
LOGIN_URL = 'login'
LOGIN_REDIRECT_URL = 'home'
LOGOUT_REDIRECT_URL = 'home'

# Password validation
AUTH_PASSWORD_VALIDATORS = [
    {
        'NAME': 'django.contrib.auth.password_validation.UserAttributeSimilarityValidator',
    },
    {
        'NAME': 'django.contrib.auth.password_validation.MinimumLengthValidator',
    },
    {
        'NAME': 'django.contrib.auth.password_validation.CommonPasswordValidator',
    },
    {
        'NAME': 'django.contrib.auth.password_validation.NumericPasswordValidator',
    },
]
```

---

### **Exercise 4.7: Create Registration Form**

**Add to `core/forms.py`:**

```python
from django.contrib.auth.forms import UserCreationForm
from django.contrib.auth.models import User

class UserRegistrationForm(UserCreationForm):
    """Custom user registration form"""
    
    email = forms.EmailField(
        required=True,
        widget=forms.EmailInput(
            attrs={
                'class': 'form-control',
                'placeholder': 'Email Address',
            }
        )
    )
    
    first_name = forms.CharField(
        max_length=30,
        required=True,
        widget=forms.TextInput(
            attrs={
                'class': 'form-control',
                'placeholder': 'First Name',
            }
        )
    )
    
    last_name = forms.CharField(
        max_length=30,
        required=True,
        widget=forms.TextInput(
            attrs={
                'class': 'form-control',
                'placeholder': 'Last Name',
            }
        )
    )
    
    class Meta:
        model = User
        fields = ['username', 'email', 'first_name', 'last_name', 'password1', 'password2']
    
    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        self.fields['username'].widget.attrs.update({
            'class': 'form-control',
            'placeholder': 'Username',
        })
        self.fields['password1'].widget.attrs.update({
            'class': 'form-control',
            'placeholder': 'Password',
        })
        self.fields['password2'].widget.attrs.update({
            'class': 'form-control',
            'placeholder': 'Confirm Password',
        })
```

---

### **Exercise 4.8: Create Auth Views**

**Add to `core/views.py`:**

```python
from django.contrib.auth import authenticate, login, logout
from django.contrib.auth.forms import AuthenticationForm, PasswordChangeForm
from django.contrib.auth.decorators import login_required
from .forms import UserRegistrationForm

def register(request):
    """User registration"""
    
    if request.method == 'POST':
        form = UserRegistrationForm(request.POST)
        if form.is_valid():
            user = form.save()
            login(request, user)  # Auto-login after registration
            messages.success(request, f'Welcome {user.username}! Registration successful.')
            return redirect('home')
    else:
        form = UserRegistrationForm()
    
    context = {
        'title': 'Register',
        'form': form,
    }
    
    return render(request, 'core/register.html', context)

def login_view(request):
    """User login"""
    
    if request.method == 'POST':
        form = AuthenticationForm(request, data=request.POST)
        if form.is_valid():
            username = form.cleaned_data.get('username')
            password = form.cleaned_data.get('password')
            user = authenticate(username=username, password=password)
            
            if user is not None:
                login(request, user)
                messages.success(request, f'Welcome back, {username}!')
                return redirect('home')
    else:
        form = AuthenticationForm()
    
    context = {
        'title': 'Login',
        'form': form,
    }
    
    return render(request, 'core/login.html', context)

def logout_view(request):
    """User logout"""
    logout(request)
    messages.info(request, 'You have been logged out.')
    return redirect('home')

@login_required
def profile(request):
    """User profile page"""
    context = {
        'title': 'My Profile',
        'user': request.user,
    }
    return render(request, 'core/profile.html', context)

@login_required
def change_password(request):
    """Change password"""
    
    if request.method == 'POST':
        form = PasswordChangeForm(user=request.user, data=request.POST)
        if form.is_valid():
            form.save()
            messages.success(request, 'Password changed successfully!')
            return redirect('profile')
    else:
        form = PasswordChangeForm(user=request.user)
    
    context = {
        'title': 'Change Password',
        'form': form,
    }
    
    return render(request, 'core/change_password.html', context)
```

**Add URL patterns:**

```python
path('register/', views.register, name='register'),
path('login/', views.login_view, name='login'),
path('logout/', views.logout_view, name='logout'),
path('profile/', views.profile, name='profile'),
path('profile/change-password/', views.change_password, name='change_password'),
```

---

### **Exercise 4.9: Create Auth Templates**

**Create `core/templates/core/register.html`:**

```html
{% extends 'core/base.html' %}

{% block title %}{{ title }}{% endblock %}

{% block content %}
<div class="container" style="max-width: 500px; margin: 0 auto;">
    <header style="background: white; padding: 2rem; border-radius: 10px; margin-bottom: 2rem; box-shadow: 0 2px 5px rgba(0,0,0,0.1);">
        <h1 style="color: #2c3e50; margin-bottom: 1rem;">{{ title }}</h1>
        <p style="color: #555;">Create your account</p>
    </header>
    
    <form method="post" style="background: white; padding: 2rem; border-radius: 10px; box-shadow: 0 2px 5px rgba(0,0,0,0.1);">
        {% csrf_token %}
        
        {% if form.non_field_errors %}
        <div style="background: #fee; padding: 1rem; border-radius: 5px; margin-bottom: 1rem;">
            {{ form.non_field_errors }}
        </div>
        {% endif %}
        
        {% for field in form %}
        <div style="margin-bottom: 1.5rem;">
            <label for="{{ field.id_for_label }}" style="display: block; margin-bottom: 0.5rem; color: #2c3e50;">
                {{ field.label }}
                {% if field.field.required %}<span style="color: #e74c3c;">*</span>{% endif %}
            </label>
            {{ field }}
            {% if field.errors %}
            <div style="color: #e74c3c; font-size: 0.9rem; margin-top: 0.3rem;">
                {{ field.errors }}
            </div>
            {% endif %}
        </div>
        {% endfor %}
        
        <button type="submit" style="background: #3498db; color: white; padding: 0.8rem 2rem; border: none; border-radius: 5px; cursor: pointer; width: 100%;">
            Register
        </button>
    </form>
    
    <p style="text-align: center; margin-top: 1rem; color: #7f8c8d;">
        Already have an account? <a href="{% url 'login' %}" style="color: #3498db;">Login here</a>
    </p>
</div>
{% endblock %}
```

**Create `core/templates/core/login.html`:**

```html
{% extends 'core/base.html' %}

{% block title %}{{ title }}{% endblock %}

{% block content %}
<div class="container" style="max-width: 400px; margin: 0 auto;">
    <header style="background: white; padding: 2rem; border-radius: 10px; margin-bottom: 2rem; box-shadow: 0 2px 5px rgba(0,0,0,0.1);">
        <h1 style="color: #2c3e50; margin-bottom: 1rem;">{{ title }}</h1>
        <p style="color: #555;">Sign in to your account</p>
    </header>
    
    <form method="post" style="background: white; padding: 2rem; border-radius: 10px; box-shadow: 0 2px 5px rgba(0,0,0,0.1);">
        {% csrf_token %}
        
        {% if form.non_field_errors %}
        <div style="background: #fee; padding: 1rem; border-radius: 5px; margin-bottom: 1rem;">
            {{ form.non_field_errors }}
        </div>
        {% endif %}
        
        {% for field in form %}
        <div style="margin-bottom: 1.5rem;">
            <label for="{{ field.id_for_label }}" style="display: block; margin-bottom: 0.5rem; color: #2c3e50;">
                {{ field.label }}
            </label>
            {{ field }}
            {% if field.errors %}
            <div style="color: #e74c3c; font-size: 0.9rem; margin-top: 0.3rem;">
                {{ field.errors }}
            </div>
            {% endif %}
        </div>
        {% endfor %}
        
        <button type="submit" style="background: #3498db; color: white; padding: 0.8rem 2rem; border: none; border-radius: 5px; cursor: pointer; width: 100%;">
            Login
        </button>
    </form>
    
    <div style="text-align: center; margin-top: 1rem; color: #7f8c8d;">
        <p>Don't have an account? <a href="{% url 'register' %}" style="color: #3498db;">Register here</a></p>
        <p><a href="{% url 'password_reset' %}" style="color: #3498db;">Forgot password?</a></p>
    </div>
</div>
{% endblock %}
```

---

### **Exercise 4.10: Update Navigation with Auth**

**Update `core/templates/core/base.html`:**

```html
<nav>
    <ul>
        <li><a href="{% url 'home' %}">Home</a></li>
        <li><a href="{% url 'archive' %}">Archive</a></li>
        <li><a href="{% url 'about' %}">About</a></li>
        <li><a href="{% url 'contact' %}">Contact</a></li>
        
        {% if user.is_authenticated %}
        <li>
            <a href="{% url 'profile' %}">{{ user.username }}</a>
            <ul style="position: absolute; background: white; box-shadow: 0 2px 5px rgba(0,0,0,0.2); border-radius: 5px; display: none;">
                <li><a href="{% url 'profile' %}">Profile</a></li>
                <li><a href="{% url 'create_post' %}">Create Post</a></li>
                <li><a href="{% url 'logout' %}">Logout</a></li>
            </ul>
        </li>
        {% else %}
        <li><a href="{% url 'login' %}">Login</a></li>
        <li><a href="{% url 'register' %}">Register</a></li>
        {% endif %}
    </ul>
</nav>
```

---

## 📚 **Day 4: File Uploads**

### **Concept: File Uploads**

Django handles file uploads through model fields and form handling.

---

### **Exercise 4.11: Add Image Field to Post**

**Update `core/models.py`:**

```python
class Post(models.Model):
    # ... existing fields ...
    
    featured_image = models.ImageField(
        upload_to='posts/',
        blank=True,
        null=True,
        help_text='Featured image for the post'
    )
    
    def __str__(self):
        return self.title
```

**Update `settings.py`:**

```python
# Media files configuration
MEDIA_URL = '/media/'
MEDIA_ROOT = os.path.join(BASE_DIR, 'media')

# Static files configuration
STATIC_URL = '/static/'
STATIC_ROOT = os.path.join(BASE_DIR, 'staticfiles')
STATICFILES_DIRS = [os.path.join(BASE_DIR, 'static')]
```

**Update `urls.py` (project level):**

```python
from django.conf import settings
from django.conf.urls.static import static

urlpatterns = [
    # ... existing patterns ...
]

# Serve media files in development
if settings.DEBUG:
    urlpatterns += static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)
    urlpatterns += static(settings.STATIC_URL, document_root=settings.STATIC_ROOT)
```

**Run migrations:**

```bash
python manage.py makemigrations core
python manage.py migrate
```

---

### **Exercise 4.12: Update PostForm**

**Update `core/forms.py`:**

```python
class PostForm(forms.ModelForm):
    class Meta:
        model = Post
        fields = ['title', 'slug', 'content', 'excerpt', 'author', 'category', 'tags', 'status', 'featured_image']
        widgets = {
            # ... existing widgets ...
            'featured_image': forms.FileInput(attrs={'class': 'form-control'}),
        }
```

---

### **Exercise 4.13: Display Featured Image**

**Update `core/templates/core/post_detail.html`:**

```html
{% if post.featured_image %}
<div style="margin: 2rem 0;">
    <img src="{{ post.featured_image.url }}" 
         alt="{{ post.title }}" 
         style="width: 100%; max-height: 400px; object-fit: cover; border-radius: 10px;">
</div>
{% endif %}
```

---

## 📚 **Day 5: Practice Project - Complete Auth System**

### **Exercise 4.14: Add Profile Model**

**Add to `core/models.py`:**

```python
class Profile(models.Model):
    """User profile extension"""
    
    user = models.OneToOneField(User, on_delete=models.CASCADE, related_name='profile')
    bio = models.TextField(blank=True)
    avatar = models.ImageField(upload_to='avatars/', blank=True, null=True)
    website = models.URLField(blank=True)
    twitter = models.CharField(max_length=50, blank=True)
    github = models.CharField(max_length=50, blank=True)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)
    
    class Meta:
        verbose_name = 'Profile'
        verbose_name_plural = 'Profiles'
    
    def __str__(self):
        return f'{self.user.username}\'s profile'
    
    def save(self, *args, **kwargs):
        """Auto-create profile on user creation"""
        is_new = self.pk is None
        super().save(*args, **kwargs)
        
        if is_new:
            # Create profile when user is created
            pass

# Signal to create profile automatically
from django.db.models.signals import post_save
from django.dispatch import receiver

@receiver(post_save, sender=User)
def create_user_profile(sender, instance, created, **kwargs):
    if created:
        Profile.objects.create(user=instance)

@receiver(post_save, sender=User)
def save_user_profile(sender, instance, **kwargs):
    instance.profile.save()
```

**Create `core/admin.py` entry:**

```python
@admin.register(Profile)
class ProfileAdmin(admin.ModelAdmin):
    list_display = ['user', 'created_at', 'updated_at']
    search_fields = ['user__username', 'bio']
    readonly_fields = ['created_at', 'updated_at']
```

---

## ✅ **Week 4 Checklist**

- [ ] Created Django forms (regular and ModelForms)
- [ ] Implemented user registration and login
- [ ] Added logout functionality
- [ ] Created user profile page
- [ ] Implemented password change
- [ ] Added file upload support
- [ ] Protected views with @login_required
- [ ] Created contact form with validation
- [ ] Updated navigation with auth status
- [ ] Added featured images to posts

---

## 🎯 **Week 4 Challenges**

### **Challenge 1: Email Verification**
Implement email verification for new user registrations.

### **Challenge 2: Social Login**
Add Google or GitHub OAuth login using django-allauth.

### **Challenge 3: Rich Text Editor**
Integrate a WYSIWYG editor (like TinyMCE) for post content.

---

## 📖 **Resources**

- [Django Forms Documentation](https://docs.djangoproject.com/en/stable/topics/forms/)
- [Django Authentication](https://docs.djangoproject.com/en/stable/topics/auth/)
- [Django File Uploads](https://docs.djangoproject.com/en/stable/topics/files/)

---

**Next Week:** Class-Based Views, REST APIs, and Advanced Features! 🚀
