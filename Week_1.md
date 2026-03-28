# 🎓 Week 1: Django Basics - Views, URLs & Templates

**Goal:** Master the fundamentals of Django's request-response cycle, create dynamic pages, and understand template inheritance.

---

## 📋 **Learning Objectives**

By the end of Week 1, you will be able to:
- ✅ Modify existing views to display dynamic content
- ✅ Create new views and URL routes
- ✅ Build templates with Django Template Language (DTL)
- ✅ Implement template inheritance for reusable layouts
- ✅ Pass data from views to templates
- ✅ Follow Django project structure conventions

---

## 📚 **Day 1: Understanding Views & Modifying Text**

### **Concept: What is a View?**

A view is a Python function or class that handles HTTP requests and returns HTTP responses. It's the "controller" in MVC pattern.

**Request → View → Template → Response**

---

### **Exercise 1.1: Modify Existing Views**

**Step 1:** Open `core/views.py`

```python
from django.shortcuts import render

def home(request):
    context = {
        'title': 'Welcome',
        'message': 'This is the home page'
    }
    return render(request, 'core/home.html', context)

def about(request):
    context = {
        'title': 'About',
        'message': 'This is the about page'
    }
    return render(request, 'core/about.html', context)
```

**Step 2:** Change the messages to test:

```python
def home(request):
    context = {
        'title': '🚀 My Awesome Django Blog',
        'message': 'Welcome to my personal blog! I write about Python, Django, and web development.'
    }
    return render(request, 'core/home.html', context)
```

**Step 3:** Run the server and see changes:

```bash
python manage.py runserver
```

Visit: `http://127.0.0.1:8000/`

---

### **Exercise 1.2: Display Dynamic Data**

**Add current date and time:**

```python
from django.shortcuts import render
from django.utils import timezone

def home(request):
    context = {
        'title': '🚀 My Awesome Django Blog',
        'message': 'Welcome to my personal blog!',
        'current_time': timezone.now(),
        'year': timezone.now().year
    }
    return render(request, 'core/home.html', context)
```

**Update template** `core/templates/core/home.html`:

```html
<!DOCTYPE html>
<html lang="en">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>{{ title }}</title>
    <style>
        body {
            font-family: Arial, sans-serif;
            max-width: 800px;
            margin: 0 auto;
            padding: 20px;
            line-height: 1.6;
        }
        header {
            background: #2c3e50;
            color: white;
            padding: 20px;
            border-radius: 5px;
        }
        .timestamp {
            color: #7f8c8d;
            font-size: 0.9em;
        }
    </style>
</head>
<body>
    <header>
        <h1>{{ title }}</h1>
    </header>
    
    <main>
        <p>{{ message }}</p>
        <p class="timestamp">Current time: {{ current_time }}</p>
        <p class="timestamp">© {{ year }} - All rights reserved</p>
    </main>
</body>
</html>
```

---

### **Use Cases for Views**

| Use Case | Code Example | When to Use |
|----------|--------------|-------------|
| Static page | `return render(request, 'page.html')` | Landing pages, about |
| Dynamic content | `context = {'data': query}` | Blogs, dashboards |
| API endpoint | `return JsonResponse(data)` | Mobile apps, AJAX |
| Redirect | `return redirect('url_name')` | After form submit |
| 404 Not Found | `raise Http404()` | Invalid resources |

---

## 📚 **Day 2: Creating New Views & URLs**

### **Concept: URL Routing**

URLs map to views through `urls.py`. Think of it as a phone book: URL → View Function.

---

### **Exercise 2.1: Create a Contact Page**

**Step 1:** Create the view in `core/views.py`:

```python
def contact(request):
    context = {
        'title': 'Contact Us',
        'email': 'contact@example.com',
        'address': '123 Django Street, Python City',
        'social_media': {
            'twitter': '@django_dev',
            'github': 'github.com/django_dev',
            'linkedin': 'linkedin.com/in/django_dev'
        }
    }
    return render(request, 'core/contact.html', context)
```

**Step 2:** Create the template `core/templates/core/contact.html`:

```html
{% extends 'core/base.html' %}

{% block content %}
<div class="contact-container">
    <h2>{{ title }}</h2>
    
    <div class="contact-info">
        <h3>Get in Touch</h3>
        <p><strong>Email:</strong> {{ email }}</p>
        <p><strong>Address:</strong> {{ address }}</p>
    </div>
    
    <div class="social-media">
        <h3>Follow Us</h3>
        <p>Twitter: {{ social_media.twitter }}</p>
        <p>GitHub: {{ social_media.github }}</p>
        <p>LinkedIn: {{ social_media.linkedin }}</p>
    </div>
    
    <div class="contact-form">
        <h3>Send a Message</h3>
        <form method="post">
            {% csrf_token %}
            <input type="text" name="name" placeholder="Your Name" required>
            <input type="email" name="email" placeholder="Your Email" required>
            <textarea name="message" placeholder="Your Message" rows="5" required></textarea>
            <button type="submit">Send</button>
        </form>
    </div>
</div>

<style>
.contact-container {
    max-width: 600px;
    margin: 0 auto;
}
.contact-info, .social-media, .contact-form {
    background: #f8f9fa;
    padding: 20px;
    margin: 10px 0;
    border-radius: 5px;
}
input, textarea, button {
    width: 100%;
    padding: 10px;
    margin: 5px 0;
    border: 1px solid #ddd;
    border-radius: 3px;
}
button {
    background: #3498db;
    color: white;
    border: none;
    cursor: pointer;
}
button:hover {
    background: #2980b9;
}
</style>
{% endblock %}
```

**Step 3:** Add the URL pattern in `core/urls.py`:

```python
from django.urls import path
from . import views

urlpatterns = [
    path('', views.home, name='home'),
    path('about/', views.about, name='about'),
    path('contact/', views.contact, name='contact'),  # Added
]
```

**Step 4:** Test it!

Visit: `http://127.0.0.1:8000/contact/`

---

### **Exercise 2.2: Create a Services Page**

**View in `core/views.py`:**

```python
def services(request):
    services_list = [
        {
            'name': 'Web Development',
            'description': 'Custom Django websites and web applications',
            'icon': '💻'
        },
        {
            'name': 'API Development',
            'description': 'RESTful APIs using Django REST Framework',
            'icon': '🔌'
        },
        {
            'name': 'Database Design',
            'description': 'Optimized database schemas and queries',
            'icon': '🗄️'
        },
        {
            'name': 'Code Review',
            'description': 'Professional code review and optimization',
            'icon': '🔍'
        }
    ]
    
    context = {
        'title': 'Our Services',
        'services': services_list
    }
    return render(request, 'core/services.html', context)
```

**Template `core/templates/core/services.html`:**

```html
{% extends 'core/base.html' %}

{% block content %}
<div class="services-container">
    <h2>{{ title }}</h2>
    
    <div class="services-grid">
        {% for service in services %}
        <div class="service-card">
            <div class="service-icon">{{ service.icon }}</div>
            <h3>{{ service.name }}</h3>
            <p>{{ service.description }}</p>
        </div>
        {% endfor %}
    </div>
</div>

<style>
.services-grid {
    display: grid;
    grid-template-columns: repeat(auto-fit, minmax(250px, 1fr));
    gap: 20px;
    margin-top: 20px;
}
.service-card {
    background: white;
    padding: 30px;
    border-radius: 10px;
    box-shadow: 0 2px 5px rgba(0,0,0,0.1);
    text-align: center;
    transition: transform 0.3s;
}
.service-card:hover {
    transform: translateY(-5px);
    box-shadow: 0 5px 15px rgba(0,0,0,0.2);
}
.service-icon {
    font-size: 3em;
    margin-bottom: 15px;
}
</style>
{% endblock %}
```

**URL in `core/urls.py`:**

```python
urlpatterns = [
    path('', views.home, name='home'),
    path('about/', views.about, name='about'),
    path('contact/', views.contact, name='contact'),
    path('services/', views.services, name='services'),  # Added
]
```

---

### **Best Practices for Views**

```python
# ✅ GOOD: Clear, organized, DRY
def dashboard(request):
    user_stats = get_user_stats(request.user)
    recent_posts = get_recent_posts(request.user)
    context = {
        'stats': user_stats,
        'posts': recent_posts,
        'title': 'Dashboard'
    }
    return render(request, 'dashboard.html', context)

# ❌ BAD: Too much logic in view
def dashboard(request):
    posts = Post.objects.filter(author=request.user)[:10]
    comments = Comment.objects.filter(user=request.user)[:5]
    # 50 more lines of logic...
    return render(request, 'dashboard.html', {
        'posts': posts,
        'comments': comments,
        'title': 'Dashboard',
        'count': posts.count()
    })
```

---

## 📚 **Day 3: Template Inheritance & Layouts**

### **Concept: Template Inheritance**

Template inheritance lets you create a base HTML layout and reuse it across multiple pages. Like CSS inheritance but for HTML structure.

---

### **Exercise 3.1: Create Base Template**

**Create `core/templates/core/base.html`:**

```html
<!DOCTYPE html>
<html lang="en">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>{% block title %}My Django Site{% endblock %}</title>
    
    {% block extra_head %}
    <!-- Child templates can add extra CSS/JS here -->
    {% endblock %}
    
    <style>
        /* Global Styles */
        * {
            margin: 0;
            padding: 0;
            box-sizing: border-box;
        }
        
        body {
            font-family: 'Segoe UI', Tahoma, Geneva, Verdana, sans-serif;
            line-height: 1.6;
            color: #333;
            background: #f5f5f5;
        }
        
        /* Navigation */
        nav {
            background: #2c3e50;
            padding: 1rem;
        }
        
        nav ul {
            list-style: none;
            display: flex;
            justify-content: center;
            gap: 2rem;
        }
        
        nav a {
            color: white;
            text-decoration: none;
            padding: 0.5rem 1rem;
            border-radius: 3px;
            transition: background 0.3s;
        }
        
        nav a:hover {
            background: #34495e;
        }
        
        /* Main Content */
        main {
            max-width: 1200px;
            margin: 2rem auto;
            padding: 0 1rem;
            min-height: calc(100vh - 200px);
        }
        
        /* Footer */
        footer {
            background: #2c3e50;
            color: white;
            text-align: center;
            padding: 2rem;
            margin-top: 2rem;
        }
        
        /* Utility Classes */
        .container {
            max-width: 1200px;
            margin: 0 auto;
            padding: 0 1rem;
        }
        
        .btn {
            display: inline-block;
            padding: 0.5rem 1rem;
            background: #3498db;
            color: white;
            text-decoration: none;
            border-radius: 3px;
            border: none;
            cursor: pointer;
        }
        
        .btn:hover {
            background: #2980b9;
        }
        
        .alert {
            padding: 1rem;
            margin: 1rem 0;
            border-radius: 3px;
        }
        
        .alert-success {
            background: #d4edda;
            color: #155724;
            border: 1px solid #c3e6cb;
        }
        
        .alert-error {
            background: #f8d7da;
            color: #721c24;
            border: 1px solid #f5c6cb;
        }
    </style>
</head>
<body>
    <!-- Navigation -->
    <nav>
        <ul>
            <li><a href="{% url 'home' %}">Home</a></li>
            <li><a href="{% url 'about' %}">About</a></li>
            <li><a href="{% url 'services' %}">Services</a></li>
            <li><a href="{% url 'contact' %}">Contact</a></li>
        </ul>
    </nav>
    
    <!-- Main Content -->
    <main>
        {% block content %}
        <!-- Child templates fill this block -->
        {% endblock %}
    </main>
    
    <!-- Footer -->
    <footer>
        <p>&copy; {% now "Y" %} My Django Site. All rights reserved.</p>
        <p>
            <a href="{% url 'about' %}" style="color: #3498db;">About</a> |
            <a href="{% url 'contact' %}" style="color: #3498db;">Contact</a>
        </p>
    </footer>
    
    {% block extra_scripts %}
    <!-- Child templates can add extra JS here -->
    {% endblock %}
</body>
</html>
```

---

### **Exercise 3.2: Update Existing Templates**

**Update `core/templates/core/home.html`:**

```html
{% extends 'core/base.html' %}

{% block title %}{{ title }} - Home{% endblock %}

{% block content %}
<div class="container">
    <header style="background: white; padding: 2rem; border-radius: 10px; margin-bottom: 2rem; box-shadow: 0 2px 5px rgba(0,0,0,0.1);">
        <h1 style="color: #2c3e50; margin-bottom: 1rem;">{{ title }}</h1>
        <p style="font-size: 1.2rem; color: #555;">{{ message }}</p>
    </header>
    
    <section class="features" style="display: grid; grid-template-columns: repeat(auto-fit, minmax(250px, 1fr)); gap: 2rem; margin: 2rem 0;">
        <div class="feature-card" style="background: white; padding: 2rem; border-radius: 10px; text-align: center; box-shadow: 0 2px 5px rgba(0,0,0,0.1);">
            <div style="font-size: 3rem; margin-bottom: 1rem;">🚀</div>
            <h3>Fast</h3>
            <p>Built with Django for performance</p>
        </div>
        
        <div class="feature-card" style="background: white; padding: 2rem; border-radius: 10px; text-align: center; box-shadow: 0 2px 5px rgba(0,0,0,0.1);">
            <div style="font-size: 3rem; margin-bottom: 1rem;">🔒</div>
            <h3>Secure</h3>
            <p>Built-in security features</p>
        </div>
        
        <div class="feature-card" style="background: white; padding: 2rem; border-radius: 10px; text-align: center; box-shadow: 0 2px 5px rgba(0,0,0,0.1);">
            <div style="font-size: 3rem; margin-bottom: 1rem;">🎨</div>
            <h3>Beautiful</h3>
            <p>Clean and modern design</p>
        </div>
    </section>
    
    <div class="timestamp" style="text-align: center; color: #7f8c8d; margin-top: 2rem;">
        <p>Current time: {{ current_time }}</p>
        <p>© {{ year }} - All rights reserved</p>
    </div>
</div>
{% endblock %}

{% block extra_scripts %}
<script>
    console.log('Home page loaded');
    // Add page-specific JavaScript here
</script>
{% endblock %}
```

**Update `core/templates/core/about.html`:**

```html
{% extends 'core/base.html' %}

{% block title %}{{ title }} - About Us{% endblock %}

{% block content %}
<div class="container">
    <div style="background: white; padding: 2rem; border-radius: 10px; box-shadow: 0 2px 5px rgba(0,0,0,0.1);">
        <h1 style="color: #2c3e50; margin-bottom: 1.5rem;">{{ title }}</h1>
        <p style="font-size: 1.1rem; line-height: 1.8;">{{ message }}</p>
        
        <hr style="margin: 2rem 0; border: none; border-top: 1px solid #eee;">
        
        <h2 style="color: #34495e; margin-bottom: 1rem;">Our Mission</h2>
        <p>To provide high-quality Django solutions for businesses of all sizes.</p>
        
        <h2 style="color: #34495e; margin: 2rem 0 1rem;">Our Team</h2>
        <p>Experienced developers passionate about Python and web technologies.</p>
        
        <div style="margin-top: 2rem;">
            <a href="{% url 'contact' %}" class="btn">Get in Touch</a>
        </div>
    </div>
</div>
{% endblock %}
```

---

### **Exercise 3.3: Create Include Templates**

**Create `core/templates/core/partials/header.html`:**

```html
<header class="page-header" style="background: linear-gradient(135deg, #667eea 0%, #764ba2 100%); color: white; padding: 3rem 1rem; text-align: center; border-radius: 10px; margin-bottom: 2rem;">
    <h1 style="font-size: 2.5rem; margin-bottom: 1rem;">{{ header_title }}</h1>
    <p style="font-size: 1.2rem; opacity: 0.9;">{{ header_subtitle }}</p>
</header>
```

**Create `core/templates/core/partials/footer.html`:**

```html
<footer class="page-footer" style="background: #2c3e50; color: white; padding: 2rem 1rem; margin-top: 3rem;">
    <div class="container" style="max-width: 1200px; margin: 0 auto;">
        <div style="display: grid; grid-template-columns: repeat(auto-fit, minmax(200px, 1fr)); gap: 2rem;">
            <div>
                <h4 style="margin-bottom: 1rem;">About</h4>
                <p style="opacity: 0.8;">A Django-powered website built with love and code.</p>
            </div>
            <div>
                <h4 style="margin-bottom: 1rem;">Quick Links</h4>
                <ul style="list-style: none;">
                    <li><a href="{% url 'home' %}" style="color: #3498db; text-decoration: none;">Home</a></li>
                    <li><a href="{% url 'about' %}" style="color: #3498db; text-decoration: none;">About</a></li>
                    <li><a href="{% url 'contact' %}" style="color: #3498db; text-decoration: none;">Contact</a></li>
                </ul>
            </div>
            <div>
                <h4 style="margin-bottom: 1rem;">Contact</h4>
                <p style="opacity: 0.8;">email@example.com</p>
                <p style="opacity: 0.8;">+1 (555) 123-4567</p>
            </div>
        </div>
        <div style="text-align: center; margin-top: 2rem; padding-top: 2rem; border-top: 1px solid #34495e;">
            <p>&copy; {% now "Y" %} All rights reserved.</p>
        </div>
    </div>
</footer>
```

**Use in templates:**

```html
{% extends 'core/base.html' %}

{% block content %}
    {% include 'core/partials/header.html' with header_title="Welcome" header_subtitle="To our website" %}
    
    <!-- Your content here -->
    
    {% include 'core/partials/footer.html' %}
{% endblock %}
```

---

## 📚 **Day 4: Template Tags & Filters**

### **Concept: Django Template Language (DTL)**

DTL has two main components:
- **Variables:** `{{ variable }}` - Display data
- **Tags:** `{% tag %}` - Control logic

---

### **Exercise 4.1: Using Template Tags**

**Update `core/views.py`:**

```python
def home(request):
    posts = [
        {'title': 'First Post', 'author': 'John', 'date': '2024-01-15', 'published': True},
        {'title': 'Second Post', 'author': 'Jane', 'date': '2024-01-16', 'published': True},
        {'title': 'Draft Post', 'author': 'John', 'date': '2024-01-17', 'published': False},
    ]
    
    context = {
        'title': '🚀 My Awesome Django Blog',
        'message': 'Welcome to my personal blog!',
        'posts': posts,
        'user_is_admin': True,  # Simulate admin user
        'show_notifications': True,
    }
    return render(request, 'core/home.html', context)
```

**Update `core/templates/core/home.html`:**

```html
{% extends 'core/base.html' %}

{% block title %}{{ title }}{% endblock %}

{% block content %}
<div class="container">
    <!-- Conditional Display -->
    {% if user_is_admin %}
    <div class="alert alert-success">
        <strong>Admin Mode:</strong> You have administrative privileges.
    </div>
    {% endif %}
    
    {% if show_notifications %}
    <div class="alert" style="background: #fff3cd; color: #856404; border: 1px solid #ffeaa7;">
        <strong>Notification:</strong> You have 3 new messages!
    </div>
    {% endif %}
    
    <header style="background: white; padding: 2rem; border-radius: 10px; margin-bottom: 2rem; box-shadow: 0 2px 5px rgba(0,0,0,0.1);">
        <h1 style="color: #2c3e50; margin-bottom: 1rem;">{{ title }}</h1>
        <p style="font-size: 1.2rem; color: #555;">{{ message }}</p>
    </header>
    
    <!-- Posts Section -->
    <section>
        <h2 style="color: #2c3e50; margin-bottom: 1.5rem;">Recent Posts</h2>
        
        {% for post in posts %}
        {% if post.published %}
        <article style="background: white; padding: 1.5rem; margin-bottom: 1rem; border-radius: 10px; box-shadow: 0 2px 5px rgba(0,0,0,0.1);">
            <h3 style="color: #3498db; margin-bottom: 0.5rem;">{{ post.title }}</h3>
            <p style="color: #7f8c8d; font-size: 0.9rem;">
                By {{ post.author }} on {{ post.date }}
            </p>
            
            {% if forloop.first %}
            <span style="background: #27ae60; color: white; padding: 0.2rem 0.5rem; border-radius: 3px; font-size: 0.8rem;">Featured</span>
            {% endif %}
            
            {% if forloop.counter|divisibleby:2 %}
            <div style="background: #f8f9fa; padding: 0.5rem; margin-top: 1rem; border-left: 3px solid #3498db;">
                <small>Even post number: {{ forloop.counter }}</small>
            </div>
            {% endif %}
        </article>
        {% endif %}
        {% empty %}
        <p style="color: #7f8c8d; text-align: center; padding: 2rem;">No posts available.</p>
        {% endfor %}
    </section>
    
    <!-- Loop Statistics -->
    <div style="margin-top: 2rem; padding: 1rem; background: #f8f9fa; border-radius: 5px;">
        <p>Total posts: {{ posts|length }}</p>
        <p>Published posts: {% for post in posts %}{% if post.published %}✓{% endif %}{% endfor %}</p>
    </div>
</div>
{% endblock %}
```

---

### **Exercise 4.2: Template Filters**

**Add more data to view:**

```python
def home(request):
    posts = [
        {'title': '  First Post  ', 'author': 'JOHN DOE', 'views': 1500},
        {'title': 'Second Post', 'author': 'jane smith', 'views': 2300},
        {'title': 'Third Post', 'author': 'Bob Johnson', 'views': 800},
    ]
    
    price = 29.99
    tax_rate = 0.08
    
    context = {
        'title': '🚀 My Awesome Django Blog',
        'posts': posts,
        'price': price,
        'tax_rate': tax_rate,
        'description': '  This is a test with extra spaces  ',
    }
    return render(request, 'core/home.html', context)
```

**Add filter examples to template:**

```html
<!-- Template Filters Examples -->
<section style="margin-top: 2rem;">
    <h2>Template Filters Demo</h2>
    
    <div style="background: white; padding: 1.5rem; border-radius: 10px; margin-bottom: 1rem;">
        <h3>Text Filters</h3>
        <p>Original: "{{ description }}"</p>
        <p>Trimmed: "{{ description|trim }}"</p>
        <p>Upper: "{{ posts.0.author|upper }}"</p>
        <p>Lower: "{{ posts.0.author|lower }}"</p>
        <p>Capitalize: "{{ posts.1.author|capfirst }}"</p>
        <p>Title: "{{ posts.1.author|title }}"</p>
    </div>
    
    <div style="background: white; padding: 1.5rem; border-radius: 10px; margin-bottom: 1rem;">
        <h3>Math Filters</h3>
        <p>Price: ${{ price }}</p>
        <p>Tax: ${{ price|add:tax_rate }}</p>
        <p>With Tax: ${{ price|add:price|floatformat:2 }}</p>
        <p>Views (first post): {{ posts.0.views }}</p>
        <p>Views + 100: {{ posts.0.views|add:100 }}</p>
    </div>
    
    <div style="background: white; padding: 1.5rem; border-radius: 10px;">
        <h3>Date Filters</h3>
        <p>Now: {% now "Y-m-d H:i:s" %}</p>
        <p>Year: {% now "Y" %}</p>
        <p>Full Date: {% now "F j, Y" %}</p>
    </div>
</section>
```

---

### **Common Template Tags Reference**

```html
<!-- Conditionals -->
{% if condition %}...{% endif %}
{% if condition %}...{% elif other %}...{% else %}...{% endif %}

<!-- Loops -->
{% for item in list %}...{% endfor %}
{% for item in list %}...{% empty %}...{% endfor %}

<!-- Includes -->
{% include 'template.html' %}
{% include 'template.html' with var1=value1 var2=value2 %}

<!-- Extends -->
{% extends 'base.html' %}
{% block name %}...{% endblock %}

<!-- URLs -->
{% url 'name' %}
{% url 'name' arg1 arg2 %}

<!-- Static Files -->
{% load static %}
{% static 'path/file.css' %}

<!-- Comments -->
{% comment %}...{% endcomment %}
{{# This is also a comment }}
```

---

### **Common Template Filters Reference**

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
{{ value|safe }}
{{ value|length_is:5 }}
{{ value|divisibleby:2 }}
{{ value|floatformat:2 }}
{{ value|addslashes }}
{{ value|escape }}
{{ value|urlencode }}
```

---

## 📚 **Day 5: Practice Project - Portfolio Website**

### **Exercise 5.1: Build a Complete Portfolio**

**Create new views in `core/views.py`:**

```python
def portfolio(request):
    projects = [
        {
            'name': 'E-commerce Platform',
            'description': 'Full-featured online store with payment integration',
            'technologies': ['Django', 'PostgreSQL', 'Redis'],
            'image': '🛒',
            'link': '#'
        },
        {
            'name': 'Blog System',
            'description': 'Multi-user blog with comments and tags',
            'technologies': ['Django', 'SQLite', 'Bootstrap'],
            'image': '📝',
            'link': '#'
        },
        {
            'name': 'Task Manager',
            'description': 'Collaborative task management with real-time updates',
            'technologies': ['Django', 'Channels', 'WebSocket'],
            'image': '✅',
            'link': '#'
        },
    ]
    
    skills = [
        {'name': 'Python', 'level': 95},
        {'name': 'Django', 'level': 90},
        {'name': 'JavaScript', 'level': 80},
        {'name': 'HTML/CSS', 'level': 85},
        {'name': 'SQL', 'level': 85},
    ]
    
    context = {
        'title': 'Portfolio',
        'projects': projects,
        'skills': skills,
        'name': 'Your Name',
        'role': 'Full Stack Developer',
    }
    return render(request, 'core/portfolio.html', context)
```

**Create `core/templates/core/portfolio.html`:**

```html
{% extends 'core/base.html' %}

{% block title %}{{ name }} - {{ title }}{% endblock %}

{% block content %}
<!-- Hero Section -->
<section style="background: linear-gradient(135deg, #667eea 0%, #764ba2 100%); color: white; padding: 4rem 1rem; text-align: center;">
    <h1 style="font-size: 3rem; margin-bottom: 1rem;">{{ name }}</h1>
    <p style="font-size: 1.5rem; opacity: 0.9;">{{ role }}</p>
    <p style="margin-top: 1rem; opacity: 0.8;">Building amazing web applications with Django</p>
</section>

<!-- Skills Section -->
<section class="container" style="margin: 3rem 0;">
    <h2 style="text-align: center; color: #2c3e50; margin-bottom: 2rem;">My Skills</h2>
    <div style="display: grid; grid-template-columns: repeat(auto-fit, minmax(250px, 1fr)); gap: 2rem;">
        {% for skill in skills %}
        <div style="background: white; padding: 1.5rem; border-radius: 10px; box-shadow: 0 2px 5px rgba(0,0,0,0.1);">
            <div style="display: flex; justify-content: space-between; margin-bottom: 0.5rem;">
                <strong>{{ skill.name }}</strong>
                <span>{{ skill.level }}%</span>
            </div>
            <div style="background: #ecf0f1; height: 10px; border-radius: 5px; overflow: hidden;">
                <div style="background: #3498db; height: 100%; width: {{ skill.level }}%;"></div>
            </div>
        </div>
        {% endfor %}
    </div>
</section>

<!-- Projects Section -->
<section class="container" style="margin: 3rem 0;">
    <h2 style="text-align: center; color: #2c3e50; margin-bottom: 2rem;">My Projects</h2>
    <div style="display: grid; grid-template-columns: repeat(auto-fit, minmax(300px, 1fr)); gap: 2rem;">
        {% for project in projects %}
        <div style="background: white; border-radius: 10px; overflow: hidden; box-shadow: 0 2px 5px rgba(0,0,0,0.1); transition: transform 0.3s;">
            <div style="background: #f8f9fa; padding: 2rem; text-align: center; font-size: 4rem;">
                {{ project.image }}
            </div>
            <div style="padding: 1.5rem;">
                <h3 style="color: #2c3e50; margin-bottom: 0.5rem;">{{ project.name }}</h3>
                <p style="color: #555; margin-bottom: 1rem;">{{ project.description }}</p>
                <div style="display: flex; flex-wrap: wrap; gap: 0.5rem;">
                    {% for tech in project.technologies %}
                    <span style="background: #e8f4fd; color: #2980b9; padding: 0.2rem 0.6rem; border-radius: 3px; font-size: 0.85rem;">
                        {{ tech }}
                    </span>
                    {% endfor %}
                </div>
                <a href="{{ project.link }}" class="btn" style="margin-top: 1rem; display: inline-block;">View Project</a>
            </div>
        </div>
        {% endfor %}
    </div>
</section>

<!-- Contact CTA -->
<section style="background: #2c3e50; color: white; padding: 3rem 1rem; text-align: center; margin: 3rem 0;">
    <h2 style="margin-bottom: 1rem;">Let's Work Together!</h2>
    <p style="margin-bottom: 2rem; opacity: 0.9;">Have a project in mind? I'd love to hear about it.</p>
    <a href="{% url 'contact' %}" class="btn" style="background: white; color: #2c3e50;">Get in Touch</a>
</section>
{% endblock %}
```

**Add URL in `core/urls.py`:**

```python
urlpatterns = [
    path('', views.home, name='home'),
    path('about/', views.about, name='about'),
    path('contact/', views.contact, name='contact'),
    path('services/', views.services, name='services'),
    path('portfolio/', views.portfolio, name='portfolio'),  # Added
]
```

**Update navigation in `base.html`:**

```html
<nav>
    <ul>
        <li><a href="{% url 'home' %}">Home</a></li>
        <li><a href="{% url 'about' %}">About</a></li>
        <li><a href="{% url 'services' %}">Services</a></li>
        <li><a href="{% url 'portfolio' %}">Portfolio</a></li>  <!-- Added -->
        <li><a href="{% url 'contact' %}">Contact</a></li>
    </ul>
</nav>
```

---

## ✅ **Week 1 Checklist**

- [ ] Modified existing views to display dynamic content
- [ ] Created at least 3 new views (contact, services, portfolio)
- [ ] Created base template with inheritance
- [ ] Used template tags (if, for, include, extends)
- [ ] Used template filters (upper, lower, length, date)
- [ ] Created reusable partial templates
- [ ] Built a complete portfolio page
- [ ] All pages use template inheritance
- [ ] Navigation works across all pages

---

## 🎯 **Week 1 Challenges**

### **Challenge 1: Add a Team Page**
Create a `/team/` page that displays team members with photos and bios.

### **Challenge 2: Add Search Functionality**
Add a search bar to the navigation that filters posts by title.

### **Challenge 3: Dark Mode Toggle**
Implement a dark mode toggle using template conditionals and CSS.

---

## 📖 **Resources**

- [Django Views Documentation](https://docs.djangoproject.com/en/stable/topics/http/views/)
- [Django Templates Documentation](https://docs.djangoproject.com/en/stable/topics/templates/)
- [Django URL Dispatcher](https://docs.djangoproject.com/en/stable/topics/http/urls/)

---

**Next Week:** Models, Databases, and Django Admin! 🗄️
