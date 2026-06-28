from fastapi import FastAPI
from pydantic import BaseModel


class Greeting(BaseModel):
    message: str


app = FastAPI(
    title="Smoke Test FastAPI Demo",
    version="0.1.0",
    description="A minimal FastAPI app for Jarvis smoke testing.",
)


@app.get("/")
def read_root() -> dict[str, str]:
    return {
        "message": "FastAPI demo is running",
        "docs": "/docs",
    }


@app.get("/hello/{name}", response_model=Greeting)
def say_hello(name: str) -> Greeting:
    return Greeting(message=f"Hello, {name}!")
