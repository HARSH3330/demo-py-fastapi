from fastapi import FastAPI

app = FastAPI(title="demo-py-fastapi")


@app.get("/health")
def health() -> dict[str, str]:
    return {"status": "ok"}
