# Fast API Demonstration

Dir
```plaintext
learn-fastapi/
├── src/
│   └── app/
│       ├── __init__.py
│       ├── main.py                  # FastAPI app entry point
│       ├── config.py                # App settings
│       ├── db.py                    # Database connection
│       ├── schemas.py               # Pydantic schemas
│       ├── repositories/
│       │   ├── __init__.py
│       │   └── shipments_repo.py    # Shipment data access
│       └── routers/
│           ├── __init__.py
│           └── shipments.py         # Shipment API routes
├── .gitignore
├── justfile                         # Command runner recipes
├── pyproject.toml                   # Project metadata and dependencies
└── README.md
```

This is a demonstration of Fast API application.

Get started
- `uv init`
- `uv venv`
- `uv sync`
- `just setup` *for creating db and .env*
- `just run-dev` to run the API locally