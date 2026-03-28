# 📘 Django Practice Exercises

Hands-on exercises organized by difficulty. Each exercise builds on your Django project and references the weekly tutorials.

---

## 🟢 Beginner Exercises (Weeks 1–2)

### Exercise 1: Personal Portfolio Page
**Goal:** Create a multi-page portfolio site using views, URLs, and templates.

**Requirements:**
1. Create 4 pages: Home, About, Projects, Contact
2. Use template inheritance with a `base.html`
3. Add a navigation bar that highlights the active page
4. Display a list of projects using context data (hardcoded dictionaries)
5. Style with inline CSS or a `<style>` block

**Steps:**
```python
# core/views.py
def projects(request):
    projects = [
        {'name': 'Blog App', 'tech': 'Django', 'description': 'A full-featured blog'},
        {'name': 'Weather App', 'tech': 'Python', 'description': 'CLI weather checker'},
        {'name': 'Portfolio', 'tech': 'Django', 'description': 'This site!'},
    ]
    return render(request, 'core/projects.html', {'projects': projects})
```

**Bonus:** Add a "featured" flag to projects and only show featured ones on the home page.

---

### Exercise 2: Quote of the Day
**Goal:** Display a random quote on each page load.

**Requirements:**
1. Create a `Quote` model with `text`, `author`, and `created_at` fields
2. Add 10+ quotes via Django admin
3. Display a random quote on the home page
4. Create a "All Quotes" page listing every quote
5. Add a "Quote Detail" page accessed by `<int:pk>`

**Hints:**
```python
# Random query
import random
from .models import Quote

def home(request):
    quotes = Quote.objects.all()
    random_quote = random.choice(quotes) if quotes else None
    return render(request, 'core/home.html', {'quote': random_quote})

# Or use Django's order_by('?') — slower but simpler
random_quote = Quote.objects.order_by('?').first()
```

---

### Exercise 3: Django Admin Customizer
**Goal:** Practice admin customization for your models.

**Requirements:**
1. Create `Book` model: title, author (CharField), genre, pages, published_date, is_available
2. Register in admin with:
   - `list_display`: title, author, genre, pages, is_available
   - `list_filter`: genre, is_available, published_date
   - `search_fields`: title, author
   - `list_editable`: is_available
   - `date_hierarchy`: published_date
   - Custom admin action: "Mark Selected as Available"
3. Add 20+ books via admin

**Code:**
```python
# core/admin.py
@admin.register(Book)
class BookAdmin(admin.ModelAdmin):
    list_display = ['title', 'author', 'genre', 'pages', 'is_available']
    list_filter = ['genre', 'is_available']
    search_fields = ['title', 'author']
    list_editable = ['is_available']
    date_hierarchy = 'published_date'
    actions = ['make_available']

    @admin.action(description='Mark selected books as available')
    def make_available(self, request, queryset):
        queryset.update(is_available=True)
```

---

## 🟡 Intermediate Exercises (Weeks 3–4)

### Exercise 4: Recipe Manager
**Goal:** Build a recipe management app with full CRUD and search.

**Requirements:**
1. Models:
   - `Recipe`: title, description, ingredients (TextField), instructions (TextField), prep_time, cook_time, servings, difficulty (choices), image, author (FK), created_at
   - `Category`: name, slug
   - `Recipe` has FK to `Category`
2. Views:
   - Recipe list with pagination (6 per page)
   - Recipe detail page showing all fields
   - Search by title and ingredients
   - Filter by category
   - Filter by difficulty
3. Forms:
   - Create recipe form with all fields
   - Only logged-in users can create recipes
4. Templates:
   - Card layout for recipe list
   - Full layout for recipe detail
   - Sidebar with categories and difficulty filters

**Model Hint:**
```python
class Recipe(models.Model):
    DIFFICULTY_CHOICES = [
        ('easy', 'Easy'),
        ('medium', 'Medium'),
        ('hard', 'Hard'),
    ]
    title = models.CharField(max_length=200)
    description = models.TextField()
    ingredients = models.TextField(help_text="One ingredient per line")
    instructions = models.TextField()
    prep_time = models.PositiveIntegerField(help_text="Minutes")
    cook_time = models.PositiveIntegerField(help_text="Minutes")
    servings = models.PositiveIntegerField(default=4)
    difficulty = models.CharField(max_length=10, choices=DIFFICULTY_CHOICES)
    category = models.ForeignKey(Category, on_delete=models.CASCADE)
    image = models.ImageField(upload_to='recipes/', blank=True)
    author = models.ForeignKey(User, on_delete=models.CASCADE)
    created_at = models.DateTimeField(auto_now_add=True)

    @property
    def total_time(self):
        return self.prep_time + self.cook_time

    def ingredients_as_list(self):
        return self.ingredients.strip().split('\n')
```

---

### Exercise 5: Event Calendar
**Goal:** Build an event listing app with date-based navigation.

**Requirements:**
1. `Event` model: title, description, location, start_date, end_date, organizer (FK), is_free, price
2. Views:
   - Upcoming events (start_date >= today), ordered by date
   - Past events archive
   - Event detail
   - Monthly archive: `/events/2024/06/`
   - Create event (login required)
3. Template features:
   - Show "FREE" badge on free events
   - Color-code based on whether event is upcoming or past
   - Show countdown for upcoming events ("In 3 days")

**View Hint:**
```python
from django.utils import timezone

class UpcomingEventsView(ListView):
    model = Event
    template_name = 'events/upcoming.html'
    context_object_name = 'events'
    paginate_by = 10

    def get_queryset(self):
        return Event.objects.filter(
            start_date__gte=timezone.now()
        ).order_by('start_date')
```

---

### Exercise 6: Contact Form with Email
**Goal:** Build a contact form that sends email notifications.

**Requirements:**
1. Contact form with: name, email, subject, message
2. Form validation (all fields required, valid email)
3. On submission:
   - Save to `ContactMessage` model
   - Send email notification (use console backend for dev)
   - Show success message
   - Redirect to thank-you page
4. Admin view of all contact messages

**Code:**
```python
# core/forms.py
class ContactForm(forms.Form):
    name = forms.CharField(max_length=100)
    email = forms.EmailField()
    subject = forms.CharField(max_length=200)
    message = forms.CharField(widget=forms.Textarea)

# core/views.py
from django.core.mail import send_mail
from django.contrib import messages

def contact(request):
    if request.method == 'POST':
        form = ContactForm(request.POST)
        if form.is_valid():
            # Save to database
            ContactMessage.objects.create(**form.cleaned_data)

            # Send email
            send_mail(
                subject=f"Contact: {form.cleaned_data['subject']}",
                message=form.cleaned_data['message'],
                from_email=form.cleaned_data['email'],
                recipient_list=['admin@example.com'],
            )

            messages.success(request, 'Message sent successfully!')
            return redirect('core:contact_thanks')
    else:
        form = ContactForm()
    return render(request, 'core/contact.html', {'form': form})
```

**Settings for development email:**
```python
EMAIL_BACKEND = 'django.core.mail.backends.console.EmailBackend'
```

---

## 🔴 Advanced Exercises (Weeks 5–7)

### Exercise 7: Blog API
**Goal:** Build a complete REST API for your blog.

**Requirements:**
1. Endpoints:
   - `GET /api/posts/` — List posts (paginated, searchable)
   - `POST /api/posts/` — Create post (authenticated)
   - `GET /api/posts/<id>/` — Post detail with comments
   - `PUT /api/posts/<id>/` — Update post (author only)
   - `DELETE /api/posts/<id>/` — Delete post (author only)
   - `POST /api/posts/<id>/comment/` — Add comment
   - `GET /api/categories/` — List categories
   - `GET /api/tags/` — List tags
2. Features:
   - Search by title and content
   - Filter by category and tag
   - Order by date or title
   - Pagination (10 per page)
   - Proper permissions (read: anyone, write: authenticated, edit/delete: author)
3. Testing:
   - Write API tests for each endpoint
   - Test permissions (anonymous vs authenticated vs author)

**Custom Permission:**
```python
# core/permissions.py
from rest_framework import permissions

class IsAuthorOrReadOnly(permissions.BasePermission):
    def has_object_permission(self, request, view, obj):
        if request.method in permissions.SAFE_METHODS:
            return True
        return obj.author == request.user
```

---

### Exercise 8: User Dashboard
**Goal:** Build a CBV-based dashboard with statistics.

**Requirements:**
1. Dashboard page (login required) showing:
   - User's post count
   - User's total comments received
   - User's most popular post (most comments)
   - Recent activity (last 5 posts + last 5 comments)
   - Draft posts vs published posts chart data
2. Profile edit page (UpdateView)
3. User's posts list with edit/delete actions
4. Use mixins for:
   - Login requirement
   - Author verification
   - Adding sidebar context

**View Hint:**
```python
class DashboardView(LoginRequiredMixin, TemplateView):
    template_name = 'core/dashboard.html'

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        user = self.request.user
        user_posts = Post.objects.filter(author=user)

        context['post_count'] = user_posts.count()
        context['comment_count'] = Comment.objects.filter(post__author=user).count()
        context['popular_post'] = user_posts.annotate(
            num_comments=Count('comments')
        ).order_by('-num_comments').first()
        context['recent_posts'] = user_posts.order_by('-created_at')[:5]
        context['draft_count'] = user_posts.filter(status='draft').count()
        context['published_count'] = user_posts.filter(status='published').count()
        return context
```

---

### Exercise 9: Full Test Suite
**Goal:** Achieve 90%+ test coverage on your blog app.

**Requirements:**
1. Model tests:
   - Test all model creation
   - Test `__str__` methods
   - Test `get_absolute_url`
   - Test model properties and methods
   - Test field constraints (max_length, required)
   - Test relationships (FK, M2M)
2. View tests:
   - Test every URL returns correct status code
   - Test correct templates are used
   - Test context data is correct
   - Test login-required views redirect anonymous users
   - Test create/update/delete with proper permissions
   - Test pagination
   - Test search functionality
3. Form tests:
   - Test valid data accepted
   - Test invalid data rejected
   - Test field-level validation
4. API tests:
   - Test list/detail endpoints
   - Test create with authentication
   - Test permissions (author-only edit/delete)

**Test Organization:**
```python
# core/tests/
# ├── __init__.py
# ├── test_models.py
# ├── test_views.py
# ├── test_forms.py
# └── test_api.py

# core/tests/test_models.py
class PostModelTest(TestCase):
    @classmethod
    def setUpTestData(cls):
        cls.user = User.objects.create_user('testuser', password='pass')
        cls.category = Category.objects.create(name='Test', slug='test')
        cls.post = Post.objects.create(
            title='Test Post',
            content='Content',
            author=cls.user,
            category=cls.category,
        )

    def test_title_max_length(self):
        max_length = self.post._meta.get_field('title').max_length
        self.assertEqual(max_length, 200)

    def test_str_representation(self):
        self.assertEqual(str(self.post), 'Test Post')

    def test_absolute_url(self):
        self.assertEqual(
            self.post.get_absolute_url(),
            f'/post/{self.post.pk}/'
        )
```

**Run with coverage:**
```bash
coverage run manage.py test
coverage report --show-missing
coverage html  # then open htmlcov/index.html
```

---

### Exercise 10: Deploy & Document
**Goal:** Deploy your blog and create documentation.

**Requirements:**
1. Deployment:
   - Move secrets to environment variables
   - Run `python manage.py check --deploy` with no warnings
   - Set up WhiteNoise for static files
   - Create `requirements.txt` with pinned versions
   - Deploy to Render or PythonAnywhere
   - Verify it works at the public URL
2. Documentation:
   - Write a `README.md` with:
     - Project description
     - Screenshots (if applicable)
     - Tech stack
     - How to install and run locally
     - How to run tests
     - API endpoint documentation
     - Environment variables needed
   - Add inline comments to complex code

**README Template:**
```markdown
# My Django Blog

A full-featured blog built with Django, featuring user authentication,
REST API, and responsive Bootstrap design.

## Tech Stack
- Django 5.x
- Django REST Framework
- Bootstrap 5
- SQLite (dev) / PostgreSQL (prod)

## Features
- User registration & authentication
- Create, edit, delete blog posts
- Categories, tags, and search
- Comment system
- REST API with browsable interface
- Responsive Bootstrap design

## Quick Start

### Prerequisites
- Python 3.10+
- pip

### Installation
\```bash
git clone https://github.com/yourusername/django-blog.git
cd django-blog
python -m venv venv
source venv/bin/activate  # Linux/Mac
pip install -r requirements.txt
\```

### Setup
\```bash
cp .env.example .env     # Copy and edit environment variables
python manage.py migrate
python manage.py createsuperuser
python manage.py runserver
\```

### Run Tests
\```bash
python manage.py test
coverage run manage.py test && coverage report
\```

## API Endpoints
| Method | URL | Description |
|--------|-----|-------------|
| GET | /api/posts/ | List all posts |
| POST | /api/posts/ | Create a post |
| GET | /api/posts/{id}/ | Post detail |
| PUT | /api/posts/{id}/ | Update a post |
| DELETE | /api/posts/{id}/ | Delete a post |

## Environment Variables
| Variable | Description | Default |
|----------|-------------|---------|
| SECRET_KEY | Django secret key | (required) |
| DEBUG | Debug mode | False |
| ALLOWED_HOSTS | Comma-separated hosts | localhost |
| DATABASE_URL | Database connection | sqlite:///db.sqlite3 |
```

---

## 🏅 Capstone Challenge: Social Bookmarking App

**Goal:** Build a complete app from scratch that isn't a blog. Apply everything you've learned.

### App: LinkHub — Social Bookmarking

Users save, organize, and share interesting links.

**Models:**
- `Link`: url, title, description, category, tags, saved_by (FK), created_at, is_public
- `Category`: name, slug, icon
- `Tag`: name, slug
- `Collection`: name, description, owner (FK), links (M2M), is_public

**Features to implement:**
1. **Week 1 skills**: Views, URLs, Templates — Home page, link detail, about page
2. **Week 2 skills**: Models, Admin — All models with admin customization
3. **Week 3 skills**: Dynamic content — Link list with pagination, search, filters
4. **Week 4 skills**: Forms — Add link form, edit form, collection form, user registration
5. **Week 5 skills**: CBVs & API — All views as CBVs, REST API for links
6. **Week 6 skills**: Testing & Performance — 80%+ test coverage, optimized queries
7. **Week 7 skills**: Deployment — Deployed to production

**Bonus Features:**
- Automatically fetch page title and description from URL (use `requests` + `beautifulsoup4`)
- Upvote/downvote links
- Import/export bookmarks
- Browser bookmarklet to save links quickly
- RSS feed of recent public links

---

## 📊 Progress Tracker

Use this to track your completion:

```
Beginner:
[  ] Exercise 1: Personal Portfolio Page
[  ] Exercise 2: Quote of the Day
[  ] Exercise 3: Django Admin Customizer

Intermediate:
[  ] Exercise 4: Recipe Manager
[  ] Exercise 5: Event Calendar
[  ] Exercise 6: Contact Form with Email

Advanced:
[  ] Exercise 7: Blog API
[  ] Exercise 8: User Dashboard
[  ] Exercise 9: Full Test Suite
[  ] Exercise 10: Deploy & Document

Capstone:
[  ] LinkHub Social Bookmarking App
```

---

## 💡 Tips for Success

1. **Don't copy-paste** — Type the code manually to build muscle memory
2. **Break it, then fix it** — Intentionally cause errors to understand them
3. **Read error messages** — Django's error pages are incredibly helpful
4. **Use the Django shell** — `python manage.py shell` for quick experiments
5. **Check the docs** — [docs.djangoproject.com](https://docs.djangoproject.com/) is excellent
6. **Git commit often** — Save your progress frequently
7. **Ask why, not how** — Understanding *why* something works matters more than the code
8. **Build your own project** — The capstone is where real learning happens
