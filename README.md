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

## Deploying on Vercel

Vercel's function filesystem is not persistent, so production uses PostgreSQL
instead of the local SQLite database. Create a Neon project, copy its pooled
PostgreSQL connection string, then add it to the Vercel project as the
`DATABASE_URL` environment variable for the environments you deploy. Keep the
URL private and do not commit it.

Set `DATABASE_URL` to a persistent PostgreSQL connection string and
`DJANGO_SECRET_KEY` to a newly generated secret in the hosting provider's
environment variables. Hosted deployments default to `DEBUG=False`. A new
database starts empty; the local SQLite database is not included in deployments.

For Render, set the web service's Build Command to:

```bash
pip install -r requirements.txt && python manage.py migrate --no-input && python manage.py collectstatic --no-input
```

This applies migrations on deploy and collects static assets. WhiteNoise serves
the collected files from `STATIC_ROOT`.
