# BloKOg

A full-stack Django blog application that provides user registration and authentication, customizable profiles with profile pictures, and complete blog post management. The project includes post creation and editing, author profiles, post topics, likes, unique slugs, about and contact pages, and a responsive user interface built with Bootstrap.

## Features

- User registration, login, and logout
- User profiles with profile pictures and interests
- Create, view, edit, and delete blog posts
- Post topics and automatic unique slugs
- Post likes and author-based post organization
- Responsive Bootstrap templates
- Django admin integration
- SQLite database for local development

## Tech Stack

- Python
- Django
- SQLite
- HTML and CSS
- Bootstrap 5
- Pillow

## Getting Started

```bash
python -m venv .venv
.venv\Scripts\activate
pip install -r requirements.txt
python manage.py migrate
python manage.py runserver
```

Open `http://127.0.0.1:8000/` in your browser.
