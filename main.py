from fastapi import FastAPI
from fastapi.responses import HTMLResponse

app = FastAPI()

posts: list[dict] = [
    {
        "id":1,
        "author": "Corey Schafer",
        "title":"FastAPI is Awesome!",
        "content":"This framework is realy easy to use and understand",
        "date_posted":"April 20, 2025"
    },
    {
        "id":2,
        "author": "Jane Doe",
        "title":"Python for Web Dev",
        "content":"Fast API makes everything better",
        "date_posted":"April 21, 2025"
    },
]

@app.get("/", response_class=HTMLResponse)
@app.get("/posts",response_class=HTMLResponse) #decorator
def home():
    return f"<h1>{posts[0]['title']}</h1>"

@app.get("/api/posts") #decorator
def get_posts():
    return posts
    