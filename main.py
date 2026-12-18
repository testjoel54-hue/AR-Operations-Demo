
import os
import uvicorn

from fastapi import FastAPI
from fastapi.responses import FileResponse
from pathlib import Path

app = FastAPI(title="AR Operations Demo")


@app.get("/")
def home():
    return FileResponse(
        Path(__file__).with_name("index.html")
    )


@app.get("/api/health")
def health():
    return {
        "status": "ok",
        "mode": "fictional-demo"
    }


if __name__ == "__main__":
    port = int(os.environ.get("PORT", "10000"))

    uvicorn.run(
        app,
        host="0.0.0.0",
        port=port
    )
