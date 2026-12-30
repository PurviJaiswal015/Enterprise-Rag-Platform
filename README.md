The .venv folder is automatically created.

The __init__.py file can remain empty. It helps make app a Python package.

uvicorn app.main:app --reload
| Command | Meaning |
|--------|--------|
| `uvicorn` | ASGI web server |
| `app.main` | Python module location |
| `:app` | FastAPI application object |
| `--reload` | Automatically restart when code changes |


pip freeze > requirements.txt

This saves the installed dependencies and their versions.
Later, another developer can install them using:
pip install -r requirements.txt

