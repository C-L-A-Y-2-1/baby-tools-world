# Baby Tools World Documentation

This documentation describes how to install, configure, test, run, and extend the Baby Tools World project.

Baby Tools World is an educational full-stack shop application built with Python and Django. The application manages product categories, products, tags, ratings, comments, and user accounts.

## Table of Contents

- [Project Overview](#project-overview)
- [Technology Stack](#technology-stack)
- [Prerequisites](#prerequisites)
- [Installation](#installation)
- [Configuration](#configuration)
- [Database Setup](#database-setup)
- [Running the Application](#running-the-application)
- [Available Features](#available-features)
- [Project Structure](#project-structure)
- [Testing](#testing)
- [Continuous Integration](#continuous-integration)
- [WSGI and Docker](#wsgi-and-docker)
- [Additional Documentation](#additional-documentation)

## Project Overview

Baby Tools World provides product listings for different categories. Users can open product detail pages, display the associated tags, read customer comments, submit a rating, and view related products.

Authenticated users can update their existing rating for a product. Guest users can submit a rating together with a name and email address.

The Django administration area provides management interfaces for categories, products, tags, and comments.

## Technology Stack

- Python 3.12
- Django 6.0.2
- SQLite
- Django Template Language
- Django authentication
- WhiteNoise
- Pillow
- python-dotenv
- coverage
- flake8
- Black
- isort
- Waitress
- Gunicorn
- Docker
- GitHub Actions

The active package dependencies are recorded in [`requirements.txt`](../requirements.txt).

## Prerequisites

The following tools should be installed before setting up the project:

- Python 3.12 or newer
- Git
- A Python editor or integrated development environment
- Optional: Docker or another OCI-compatible container engine

## Installation

Clone the repository and enter the project directory:

```bash
git clone <repository-url>
cd baby-tools-world
```

Create and activate a virtual environment.

PowerShell on Windows:

```powershell
py -3.12 -m venv my-venv
.\my-venv\Scripts\Activate.ps1
```

macOS or Linux:

```bash
python3.12 -m venv my-venv
source my-venv/bin/activate
```

Install all project dependencies:

```bash
python -m pip install --upgrade pip
python -m pip install -r requirements.txt
```

## Configuration

Copy the example environment file before starting the application.

PowerShell on Windows:

```powershell
Copy-Item example.env src\.env
```

macOS or Linux:

```bash
cp example.env src/.env
```

The following environment variables are supported:

| Variable | Purpose | Default |
| --- | --- | --- |
| `ALLOWED_HOSTS` | Comma-separated hosts that may access the application | `localhost,127.0.0.1,0.0.0.0` |
| `DEBUG` | Enables Django debug behavior when set to `true` | `true` |
| `AUTHOR` | Optional author name displayed in the footer | Not set |

Do not commit real secrets or production credentials. The Django secret key and deployment settings must be reviewed before the application is used in a production environment.

## Database Setup

Change to the Django project directory and apply all migrations:

```bash
cd src
python manage.py makemigrations
python manage.py migrate
```

The default database is stored at `src/db.sqlite3`.

Create an administrator account if access to the Django administration area is required:

```bash
python manage.py createsuperuser
```

Example categories and products can be loaded with the included management command:

```bash
python manage.py seed_db
```

## Running the Application

Start the Django development server from the `src` directory:

```bash
python manage.py runserver
```

Open `http://127.0.0.1:8000/` in a browser.

The Django administration area is available at `http://127.0.0.1:8000/admin/`.

## Available Features

The application provides the following main features:

- Product list with category filtering
- Product detail pages
- Product descriptions and images
- Product tags
- Average ratings and rating counts
- Authenticated and guest comments
- Related products
- User registration
- User login and logout
- Django administration for categories, products, tags, and comments
- Database seeding for demonstration data

An authenticated user can submit a review once and update the existing review. Guest users can submit reviews without authenticating.

After a successful review submission, the review form is cleared while the saved review remains associated with the product.

## Project Structure

```text
baby-tools-world/
├── .github/workflows/
├── docs/
│   ├── README.md
│   ├── testing.md
│   └── wsgi.md
├── src/
│   ├── btw_app/
│   ├── products/
│   ├── users/
│   ├── static/
│   ├── templates/
│   └── manage.py
├── Dockerfile
├── entrypoint.sh
├── example.env
├── pyproject.toml
├── requirements.txt
└── README.md
```

The `products` application contains category, product, tag, and comment models. It also contains product views, routes, forms, administration configuration, management commands, templates, and tests.

The `users` application contains registration, login, and logout functionality.

The `btw_app` package contains project settings and the root URL configuration.

## Testing

Run the complete Django test suite from the `src` directory:

```bash
python manage.py test
```

Run tests with coverage:

```bash
coverage run --branch --omit=manage.py,test*.py manage.py test
coverage report -m --skip-covered --skip-empty
```

The GitHub Actions workflow requires at least 69 percent branch coverage.

Detailed testing instructions are available in [`testing.md`](testing.md).

## Continuous Integration

GitHub Actions executes a lint job and a test job.

The lint job runs:

- flake8
- `black --check`
- `isort --check-only`

The test job runs the Django test suite with coverage. The test job starts only after the lint job succeeds.

The workflow is defined in [`.github/workflows/lint_and_test.yml`](../.github/workflows/lint_and_test.yml).

## WSGI and Docker

The project includes Gunicorn and Waitress as WSGI server dependencies.

Run Waitress locally:

```bash
cd src
waitress-serve --host=0.0.0.0 --port=8000 btw_app.wsgi:application
```

Run Gunicorn on a compatible system:

```bash
cd src
gunicorn --bind 0.0.0.0:8000 btw_app.wsgi:application
```

Build the Docker image:

```bash
docker build -t baby-tools-world:local .
```

Run the Docker container:

```bash
docker run --rm -it -p 8000:8000 baby-tools-world:local
```

More WSGI information is available in [`wsgi.md`](wsgi.md).

## Additional Documentation

- [`testing.md`](testing.md) explains Django test discovery, test concepts, and coverage commands.
- [`wsgi.md`](wsgi.md) explains Waitress and Gunicorn setup.
- [`../README.md`](../README.md) provides the repository-level overview.
