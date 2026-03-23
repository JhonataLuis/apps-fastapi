from fastapi import FastAPI
from datetime import UTC, datetime

app = FastAPI()


@app.get("/posts/{framework}")
def read_posts(framework: int):
    return {
        "posts": [
            {"title": f"Criando uma aplicação com {framework}", "date": datetime.now(UTC)},
            {"title": f"Internacionalizando uma app {framework}", "date": datetime.now(UTC)}
        ]
    }
