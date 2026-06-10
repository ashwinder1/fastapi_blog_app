from fastapi import FastAPI

app = FastAPI()

posts : list[dict] = [
    {
        "id": 1,
        "author":"Ashwinder",
        "title": "FastAPI is awesome",
        "content": "This framework is really easy and super fast.",
        "date_posted": "June 08, 2026",
    },
    {
        "id": 2,
        "author":"Raman",
        "title": "Python is great for web development",
        "content": "Python is great for web development and FastAPI makes it even better ",
        "date_posted": "June 09, 2026",
    }
]

@app.get("/")   # uses decorators to define routes -- home route here
def home():
    return {"message": "Hello World!"} # fastapi auto convert this to JSON


@app.get("/api/posts")
def get_posts():
    return posts