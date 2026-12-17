# Baby Tools World

This repository contains the source code of the 'Baby Tools World' which is a simple full stack shop application written in Python using Django 6.
The project was developed for educational purposes only and therefore has no claim to feature completeness, or only minimal claims regarding application security, user experience, or design.

> [!NOTE]
> This project assumes you already know the python programming language

## Table of Contents

- [Prerequisites](#prerequisites)
- [Quickstart](#quickstart)
- [Technology Stack](#technology-stack)
- [Available Features](#available-features)
- [Project Structure](#project-structure)
- [Usage](#usage)
- [Testing](#testing)
- [Continuous Integration](#continuous-integration)
- [Running with a WSGI Server](#running-with-a-wsgi-server)
- [Seeding the application with data](#seeding-the-application-with-data)
- [Containerization](#containerization)

## Technology Stack

| Area | Technology |
| --- | --- |
| Language | Python 3.12 |
| Web framework | Django 6.0.2 |
| Database | SQLite |
| Templates | Django Template Language |
| Authentication | Django authentication system |
| Static files | Django and WhiteNoise |
| Image handling | Pillow |
| Environment variables | python-dotenv |
| Testing | Django test runner and coverage |
| Code quality | flake8, Black, and isort |
| WSGI servers | Waitress and optional Gunicorn |
| Containerization | Docker |
| CI | GitHub Actions |

## Available Features

- Product lists with category filtering
- Product detail pages with descriptions and images
- Product tags with an empty-state message
- Average ratings and rating counts
- Authenticated and guest comments
- Related products
- User registration, login, and logout
- Django administration for categories, products, tags, and comments
- Database seeding for demonstration data

## Prerequisites

To work with this repository, install:

- Python 3.12 or newer
- Git
- An editor or IDE of your choice
- Optionally, an OCI-compliant container engine such as Docker or Podman

## Quickstart

1. Clone the repository and enter the project directory:

   ```bash
   git clone <repository-url>
   cd baby-tools-world
   ```

1. Optionally create and activate a virtual environment:

   ```bash
   python -m venv my-venv
   ```

   - Windows: `my-venv\Scripts\activate`
   - macOS/Linux: `source my-venv/bin/activate`

1. Install the dependencies:

   ```bash
   pip install -r requirements.txt
   ```

1. Create the application environment file:

   ```bash
   # Windows PowerShell
   Copy-Item example.env src\.env

   # macOS/Linux
   cp example.env src/.env
   ```

1. Go to the Django project directory and prepare the database:

   ```bash
   cd src
   python manage.py makemigrations
   python manage.py migrate
   ```

1. Start the development server:

   ```bash
   python manage.py runserver
   ```

1. Open `http://127.0.0.1:8000` in your browser.

To access the Django admin, create an administrator account with `python manage.py createsuperuser`.

## Project Structure

- `.gitlab`: GitLab specific project files
- `.github`: GitHub specific project files
- `src`: application source code, containing the django project, apps, and other files
- `requirements.txt`: the project dependencies

### Apps Overview

The project is modularized into several apps:

- `products`: Manages product listings and categories
- `users`: Handles user authentication and registration.

Each app has its own `models.py`, `views.py`, `urls.py`, and `admin.py` files to encapsulate its functionality.

### Product Tags

Products can be assigned one or more tags through the Django model `Product.tags`.
The relationship uses Django's `ManyToManyField`, so a tag can be connected to multiple products and a product can have multiple tags.

Tags are included on the product detail page below the rating summary.
When tags are assigned, the page renders each tag name as a badge.
When no tags are assigned, it displays `no tags available`.

Tags can be created and assigned in the Django admin.
The product admin also provides a filter for the `tags` field.

### Review Submission

The product detail page calculates and displays the average rating and the number of submitted comments.
Authenticated users can update their existing comment and rating for a product.
Guest users can submit a comment with a name and email address.

After a successful submission, the view redirects with the `submitted=1` query parameter.
This prevents the existing review of an authenticated user from being used as initial form data after the submission and leaves the rating and comment fields empty.

### Migrations

The tag functionality required model changes in `src/products/models.py`.
The corresponding database migrations are stored in `src/products/migrations/`.

After changing the models, create migrations and apply them with:

```bash
cd src
python manage.py makemigrations
python manage.py migrate
```

Migration files should be committed together with the model changes.
Use `python manage.py makemigrations --check` to verify that no model changes are missing migrations.

## Usage

In this section you can read about the project a bit more in detail.

### Configuration

The application reads environment variables from `src/.env` when Django commands are run from `src`.
This file is optional for local development, but you can copy `example.env` and adjust it to your environment:

```bash
cp example.env src/.env
```

Available variables:

- `ALLOWED_HOSTS`: Comma-separated host names accepted by Django. The default is `localhost,127.0.0.1,0.0.0.0`.
- `DEBUG`: Set to `true` for development or `false` for production. The default is `true`.
- `AUTHOR`: Optional name shown in the application's footer.

### Running the linting tools

> [!tip]
> In order to run the routines below the required packages must be installed (done after running `pip install -r requirements.txt`).
>
> If you are using a virtual environment this also needs to be activated.

To run code-quality checks that check the code-style and formatting you can run the following commands in your terminal:

```bash
# to format the python code
black .
# to apply correct sorting for imports
isort .
```

#### When to run this

You should check the code-style before pushing the commits to the remote repository.
In case you forgot it and somehow violated a rule, the CI workflow will fail -> run linting, add changes, commit, push -> see if pipeline passes

> [!note]
> If a CI workflow fails, you should check the logs to find out where the workflow failed and what was the reason for this failure.

### Testing

This project contains tests for the corresponding apps in the respective packages.
Tests in Django can either be located in a `tests.py` file within a django-app, or you could also have a module named `tests` (essentially a folder with an `__init__.py` file).

> [!TIP]
> The django testrunner will by default discover tests by finding all python files that contain the word `test` in their name, e.g. `test.py`, `test_model.py`, or similar.

Example Structure:

```console
baby-tool-world/src/products
├───management
├───migrations
├───templates
└───tests <-- this is the module
      ├───__init__.py
      ├───test_category_model.py <-- this is a test file
      └───test_category_model.py <-- this is a test file too
```

#### Running tests

To run the tests with the `django testrunner` you can use the following command:

- `python manage.py test`, you need to run this in the folder where `manage.py` lives -> `src`

For more information about testing, refer to the testing documentation in this repository, see [testing documentation](./docs/testing.md)

### Continuous Integration

GitHub Actions runs two jobs:

1. The lint job runs flake8, `black --check`, and `isort --check-only`.
2. The test job runs the Django test suite with coverage.

The test job starts only after the lint job succeeds.
The workflow requires at least 69 percent branch coverage and is defined in [`.github/workflows/lint_and_test.yml`](.github/workflows/lint_and_test.yml).

### Running with a WSGI Server

**WSGI** (Web Server Gateway Interface) is a specification that defines a standard interface between web servers and Python web applications or frameworks.
It acts as a bridge, allowing web servers to communicate with Python applications in a consistent manner.

In Django deployments, WSGI is used to serve the application in a production environment.
It enables the web server (e.g., Gunicorn, uWSGI, or Apache with mod_wsgi) to forward
requests to the Django application and return responses to the client. This ensures that
the application can handle HTTP requests efficiently and reliably in a scalable setup.

> `gunicorn` and `waitress` are similar tools and can be used for the same purpose,
> but sometimes running `gunicorn` on windows results in problems that can be circumvented by using `waitress` instead.
>
> `gunicorn` is currently commented out in `requirements.txt` and is optional.
> `waitress` is the currently active WSGI server dependency.
>
> See the following [quote](https://docs.gunicorn.org/en/stable/index.html) from the official gunicorn website:
>> Gunicorn ‘Green Unicorn’ is a Python WSGI HTTP Server for UNIX.

For more information about WSGI and its configuration, see the [wsgi documentation](./docs/wsgi.md).

### Seeding the application with data

This section will guide you through the process of providing an initial seed to the application.

To initially seed the application you can run the management command `seed_db` to fill the database with some categories and testing products.

In order to run that command go to the directory where your `manage.py` file is stored and run the following command:

```bash
python manage.py seed_db
```

### Containerization

This section should give a brief overview about the containerization of the django app.

> [!NOTE]
> This guide assumes you are using the docker engine, docker desktop, or anything similar.
> For other tools that are compliant with the OCI spec the commands will be slightly different, but more or less the same.

#### Build an image

You can build the container image by running the following command in your terminal:

```bash
# use -t to provide a tag together with the image name
# -> baby-tools-world is the image name, 'local' is the tag
docker build -t baby-tools-world:local .
```

#### Run a container

To start a container based on the image, use the following command in your terminal:

```bash
docker run --rm -it -p 8000:8000 baby-tools-world:local
```

In order to overwrite predefined environment configuration in the app, you can specify an `.env` file by adding the option to the command like below:

```bash
docker run --rm -it -p 8000:8000 --env-file src/.env baby-tools-world:local
```

For a step-by-step deployment on a Linux VM, see [VM Deployment](./docs/vm-deployment.md).
