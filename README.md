# Django Backend Template

A Django backend template project configured with Poetry for dependency management.

## Prerequisites

- Python 3.12+
- [Poetry](https://python-poetry.org/docs/#installation)

## Setup Steps

1.  **Install Dependencies**

    Install the project dependencies using Poetry:

    ```bash
    poetry install
    ```

2.  **Apply Migrations**

    Set up the database by running migrations:

    ```bash
    poetry run python manage.py migrate
    ```

## How to Run Tests

This project is configured to use `pytest`. Run the full test suite with:

```bash
poetry run pytest
```

## How to Start Server

Start the local development server:

```bash
poetry run python manage.py runserver
```

The server will start at `http://127.0.0.1:8000/`.

You can verify the server status by checking the health endpoint:
`http://127.0.0.1:8000/health/`