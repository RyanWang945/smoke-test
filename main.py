from fastapi import FastAPI


app = FastAPI()


@app.get("/hello/{username}")
def hello_user(username: str) -> dict[str, str]:
    return {"message": f"hello {username}"}


if __name__ == "__main__":
    import uvicorn

    uvicorn.run(app, host="0.0.0.0", port=8000)
