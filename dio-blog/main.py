from typing import Annotated

from fastapi import Cookie, FastAPI, Response, status
from datetime import UTC, datetime
from pydantic import BaseModel

app = FastAPI()

fake_db = [
    {"title": f"Criando uma aplicação com Django", "date": datetime.now(UTC), "published": True},
    {"title": f"Internacionalizando uma app FastApi", "date": datetime.now(UTC), "published": True},
    {"title": f"Criando uma aplicação com Numpy", "date": datetime.now(UTC), "published": True},
    {"title": f"Internacionalizando uma app Panda", "date": datetime.now(UTC), "published": False},
]

class Post(BaseModel):
    title: str
    date: datetime = datetime.now(UTC)
    published: bool = False
    author: str

class Foo(BaseModel):
    bar: str

@app.get("/foobar/", response_model=Foo)
def foobar() -> dict[str, str]:
    return {"bar": "foo", "message": "Hello word"}

@app.post("/posts/", status_code=status.HTTP_201_CREATED)
def create_post(post: Post):
    fake_db.append(post.model_dump())
    return post


@app.get("/posts")
def read_posts(response: Response, published: bool, limit: int, skip: int = 0, ads_id: Annotated[str | None, Cookie()] = None):
    print(f"Cookie: {ads_id}")
    return [post for post in fake_db[skip: skip + limit] if post["published"] is published]
    

@app.get("/posts/{framework}")
def read_framework_posts(framework: str):
    return {
        "posts": [
            {"title": f"Criando uma aplicação com {framework}", "date": datetime.now(UTC)},
            {"title": f"Internacionalizando uma app {framework}", "date": datetime.now(UTC)},
        ]
    }


