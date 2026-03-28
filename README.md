# Django Project - myproject

A modern Django web application with best practices.

## Setup

1. **Activate virtual environment:**
   ```bash
   source venv/bin/activate
   ```

2. **Install dependencies:**
   ```bash
   pip install -r requirements.txt
   ```

3. **Run migrations:**
   ```bash
   python manage.py migrate
   ```

4. **Create superuser (optional):**
   ```bash
   python manage.py createsuperuser
   ```

5. **Run development server:**
   ```bash
   python manage.py runserver
   ```

   Visit http://127.0.0.1:8000/

## Project Structure

```
Django_Test/
├── myproject/          # Project settings
│   ├── settings.py     # Configuration
│   ├── urls.py         # URL routing
│   └── wsgi.py         # WSGI entry point
├── core/              # Main application
│   ├── models.py       # Database models
│   ├── views.py        # Request handlers
│   └── urls.py         # App URLs
├── manage.py          # Django CLI
├── requirements.txt   # Dependencies
└── README.md         # This file
```

## Next Steps

- Add models in `core/models.py`
- Create views in `core/views.py`
- Configure URLs in `core/urls.py` and `myproject/urls.py`
- Add templates and static files

## Development

- Use `python manage.py makemigrations` after model changes
- Use `python manage.py migrate` to apply migrations
- Use `python manage.py test` to run tests
