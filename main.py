from fastapi import FastAPI, Request
from fastapi.staticfiles import StaticFiles
from fastapi.templating import Jinja2Templates
from fastapi.responses import HTMLResponse

app = FastAPI()

# Mount static files and setup templates
app.mount("/static", StaticFiles(directory="static"), name="static")
templates = Jinja2Templates(directory="templates")

@app.get("/", response_class=HTMLResponse)
async def read_root(request: Request):
    return templates.TemplateResponse(
        "index.html", 
        {"request": request, "message": "Hello from FastAPI!"}
    )

@app.get("/api/hello")
async def hello():
    return {"message": "Hello World"}

@app.get("/api/users/{user_id}")
async def read_user(user_id: int, q: str = None):
    return {"user_id": user_id, "q": q}
