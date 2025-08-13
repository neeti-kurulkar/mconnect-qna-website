from fastapi import Depends, FastAPI, Request, Form
from fastapi.responses import HTMLResponse
from starlette.responses import RedirectResponse
from sqlalchemy.orm import Session
from fastapi.staticfiles import StaticFiles
from fastapi.templating import Jinja2Templates
from fastapi import HTTPException
from typing import Annotated

from model import User, Post, Topic, Response
import schema
from database import SessionLocal, engine
import model


def get_database_session():
    try:
        db = SessionLocal()
        yield db
    finally:
        db.close()


app = FastAPI()
model.Base.metadata.create_all(bind=engine)

app.mount("/static", StaticFiles(directory="static"), name="static")
templates = Jinja2Templates(directory="templates")


@app.get("/", response_class=HTMLResponse)
async def read_item(request: Request, db: Session = Depends(get_database_session)):
    records = db.query(User).all()
    return templates.TemplateResponse("index.html", {"request": request, "data": records})


@app.get("/login", response_class=HTMLResponse)
async def login(request: Request):
    return templates.TemplateResponse("login.html", {"request": request})


@app.get("/register", response_class=HTMLResponse)
async def register(request: Request):
    return templates.TemplateResponse("register.html", {"request": request})


@app.get("/home", response_class=HTMLResponse)
async def home(request: Request):
    return templates.TemplateResponse("index.html", {"request": request})


@app.get("/about", response_class=HTMLResponse)
async def about(request: Request):
    return templates.TemplateResponse("about.html", {"request": request})


@app.get("/posts/{user_id}/{topic_id}", response_class=HTMLResponse)
async def posts(request: Request, topic_id: int, user_id: int, db: Session = Depends(get_database_session)):
    topic = db.query(Topic).filter(Topic.topic_id == topic_id).first()
    user = db.query(User).filter(User.user_id == user_id).first()
    user_posts = db.query(Post.post_id, Post.user_id, Post.topic_id, Post.post_content, Post.post_date, User.user_name, User.user_type, User.user_email).join(User, Post.user_id == User.user_id).filter(Post.topic_id == topic_id).all()
    
    return templates.TemplateResponse("posts.html", {"request": request, "topic_id": topic_id, "user_id": user_id, "user_posts": user_posts, "topic": topic, "user": user})


@app.get("/responses/{user_id}/{topic_id}/{post_id}", response_class=HTMLResponse)
async def responses(request: Request, topic_id: int, user_id: int, post_id: int, db: Session = Depends(get_database_session)):
    user = db.query(User).filter(User.user_id == user_id).first()
    user_post = db.query(Post.post_id, Post.user_id, Post.topic_id, Post.post_content, Post.post_date, User.user_name, User.user_type, User.user_email).join(User, Post.user_id == User.user_id).filter(Post.post_id == post_id).first()
    user_responses = db.query(Response.user_id, Response.post_id, Response.response_id, Response.response_content, Response.response_date, User.user_name, User.user_type).join(User, Response.user_id == User.user_id).filter(Response.post_id == post_id).all()
    
    return templates.TemplateResponse("response.html", {"request": request, "topic_id": topic_id, "user": user, "user_id": user_id, "post_id": post_id, "user_post": user_post, "user_responses": user_responses})


@app.get("/user/{user_email}", response_class=HTMLResponse)
def read_user(request: Request, user_email: str, db: Session = Depends(get_database_session)):
    user = db.query(User).filter(User.user_email == user_email).first()
    if user:
        return templates.TemplateResponse("login.html", {"request": request, "user": user})
    else:
        raise HTTPException(status_code=404, detail="User not found")


@app.get("/user/{user_email}/topics", response_class=HTMLResponse)
def get_user_topics(request: Request, user_email: str, db: Session = Depends(get_database_session)):
    user = db.query(User).filter(User.user_email == user_email).first()
    if not user:
        raise HTTPException(status_code=404, detail="User not found")
        
    topics = db.query(Topic).all()
    return templates.TemplateResponse("topic.html", {"request": request, "topics": topics, "user_id": user.user_id, "user_name": user.user_name})


@app.post("/user/")
async def create_user(
    user_name: Annotated[str, Form(...)], 
    user_email: Annotated[str, Form(...)], 
    user_department: Annotated[str, Form(...)], 
    user_type: Annotated[str, Form(...)], 
    user_password: Annotated[str, Form(...)], 
    user_password_repeat: Annotated[str, Form(...)],
    db: Session = Depends(get_database_session)
):
    if user_password != user_password_repeat:
        raise HTTPException(status_code=400, detail="Passwords do not match")
        
    user = User(
        user_name=user_name,
        user_email=user_email,
        user_department=user_department,
        user_type=user_type,
        user_password=user_password
    )
    db.add(user)
    db.commit()
    db.refresh(user)
    response = RedirectResponse(f'/', status_code=303)
    return response


@app.post("/user/login")
async def login_user(db: Session = Depends(get_database_session), user_email: str = Form(...), user_password: str = Form(...)):
    user = db.query(User).filter(User.user_email == user_email).first()
    if user and user.user_password == user_password:
        response = RedirectResponse(f'/user/{user.user_email}/topics', status_code=303)
        return response
    else:
        raise HTTPException(status_code=401, detail="E-mail or password is incorrect")


@app.post("/post/")
async def create_post(
    db: Session = Depends(get_database_session), 
    post_content: str = Form(...), 
    topic_name: str = Form(...), 
    user_id: int = Form(...)
):
    topic = db.query(Topic).filter(Topic.topic_name == topic_name).first()
    if not topic:
        raise HTTPException(status_code=404, detail="Topic not found")
        
    post = Post(post_content=post_content, user_id=user_id, topic_id=topic.topic_id)
    db.add(post)
    db.commit()
    db.refresh(post)
    response = RedirectResponse(f'/posts/{user_id}/{topic.topic_id}', status_code=303)
    return response


@app.post("/response")
async def create_response(
    db: Session = Depends(get_database_session), 
    response_content: str = Form(...), 
    user_id: int = Form(...), 
    topic_id: int = Form(...), 
    post_id: int = Form(...)
):
    post_response = Response(response_content=response_content, user_id=user_id, post_id=post_id)
    db.add(post_response)
    db.commit()
    db.refresh(post_response)
    response = RedirectResponse(f'/responses/{user_id}/{topic_id}/{post_id}', status_code=303)
    return response