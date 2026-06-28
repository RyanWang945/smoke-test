# smoke-test
for jarvis smoke test

## FastAPI demo

This repository contains a minimal FastAPI application with a root endpoint and
a greeting endpoint.

### Install

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -e ".[dev]"
```

### Run

```powershell
uvicorn app.main:app --reload
```

Open http://127.0.0.1:8000/docs for the interactive API documentation.

### Test

```powershell
pytest
```
