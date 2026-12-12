from fastapi import FastAPI,Request,HTTPException,status
from fastapi.templating import Jinja2Templates
from fastapi.staticfiles import StaticFiles
from fastapi.responses import HTMLResponse # this will allow us to return html page/ html output
app=FastAPI()
app.mount("/static",StaticFiles(directory="static"),name="static")
templates=Jinja2Templates(directory="templats")
posts: list[dict] = [
    {
        "id": 1,
        "author": "Corey Schafer",
        "title": "FastAPI is Awesome",
        "content": "This framework is really easy to use and super fast.",
        "date_posted": "April 20, 2025",
    },
    {
        "id": 2,
        "author": "Jane Doe",
        "title": "Python is Great for Web Development",
        "content": "Python is a great language for web development, and FastAPI makes it even better.",
        "date_posted": "April 21, 2025",
    },
]


#@app.get("/")
#def home():
#    return {"message":"Hello world!"}

#include_in_schema: hides routs from docs
#you can redirect two different domains to same page by adding extra decorator , below posts and lists will direct to same pages 
#@app.get("/posts",include_in_schema=False)
#@app.get("/list",include_in_schema=False)
#def post():
#    return posts

#html output
@app.get("/html-list",response_class=HTMLResponse)
def html():
    return f"<h1>{posts[0]}</h1>"

@app.get("/",name="home")
@app.get("/posts",name="posts")
def home(request:Request):
    return templates.TemplateResponse(request,"home.html",{"posts":posts,"title":"Home"})

@app.get("/posts/{post_id}")
def getpost(post_id:int):
    for post in posts:
        if(post.get("id")==post_id):
            return post
    raise HTTPException(status_code=status.HTTP_404_NOT_FOUND,detail="post not found")