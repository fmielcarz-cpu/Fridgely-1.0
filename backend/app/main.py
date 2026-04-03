import random
from typing import Optional

from fastapi import FastAPI, Body
from pydantic import BaseModel


app = FastAPI()

class Post(BaseModel):
    title: str
    content: str
    published: bool = True
    rating: Optional[int] = None

my_feed = [{"title": "title of post 1", "content": 'content of post 1', "id": 1}, {"title": "title of post 2", "content": 'content of post 2', "id": 2}]

@app.get("/")
def root():
    return {"message": "Hello World"}

@app.get("/feed")
def get_posts():
    return {"data": my_feed}


@app.post("/feed")
def create_posts(post: Post):
    post_dict = post.model_dump()
    post_dict['id'] = random.randint(0, 999999)
    my_feed.append(post_dict)
    return {"data": post_dict}