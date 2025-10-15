from fastapi import FastAPI, Request, Form
from fastapi.responses import HTMLResponse, RedirectResponse
from fastapi.staticfiles import StaticFiles
from fastapi.templating import Jinja2Templates
from starlette.middleware.sessions import SessionMiddleware
from webapp.database import get_products, add_product, delete_product, init_db
from dotenv import load_dotenv
from contextlib import asynccontextmanager
import os


# --- Настройки окружения ---
load_dotenv()
ADMIN_LOGIN = os.getenv("ADMIN_LOGIN", "admin")
ADMIN_PASS = os.getenv("ADMIN_PASS", "1234")
SECRET_KEY = os.getenv("SECRET_KEY", "supersecretkey")


# --- Инициализация приложения ---
@asynccontextmanager
async def lifespan(app: FastAPI):
    init_db()
    yield


app = FastAPI(lifespan=lifespan)
app.add_middleware(SessionMiddleware, secret_key=SECRET_KEY)
app.mount("/static", StaticFiles(directory="webapp/static"), name="static")
templates = Jinja2Templates(directory="webapp/templates")


# --- Проверка авторизации ---
def is_admin(request: Request) -> bool:
    return request.session.get("admin_logged_in", False)


# ---------- MINIAPP ----------
@app.get("/", response_class=HTMLResponse)
async def miniapp(request: Request):
    products = get_products()
    return templates.TemplateResponse("miniapp.html", {"request": request, "products": products})


# ---------- ADMIN ----------
@app.get("/admin/login", response_class=HTMLResponse)
async def admin_login_page(request: Request):
    return templates.TemplateResponse("login.html", {"request": request, "error": None})


@app.post("/admin/login", response_class=HTMLResponse)
async def admin_login_action(request: Request, username: str = Form(...), password: str = Form(...)):
    if username == ADMIN_LOGIN and password == ADMIN_PASS:
        request.session["admin_logged_in"] = True
        return RedirectResponse(url="/admin", status_code=303)
    return templates.TemplateResponse("login.html", {"request": request, "error": "Неверный логин или пароль"})


@app.get("/admin/logout")
async def admin_logout(request: Request):
    request.session.clear()
    return RedirectResponse(url="/admin/login")


@app.get("/admin", response_class=HTMLResponse)
async def admin_panel(request: Request):
    if not is_admin(request):
        return RedirectResponse(url="/admin/login")
    return templates.TemplateResponse("admin.html", {"request": request})


@app.get("/admin/new_product", response_class=HTMLResponse)
async def new_product_page(request: Request):
    if not is_admin(request):
        return RedirectResponse(url="/admin/login")
    return templates.TemplateResponse("new_product.html", {"request": request})


@app.post("/admin/new_product")
async def add_product_action(request: Request, name: str = Form(...), image: str = Form(...), ozon_link: str = Form(...), wildberries_link: str = Form(...)):
    if not is_admin(request):
        return RedirectResponse(url="/admin/login")
    add_product(name, image, ozon_link, wildberries_link)
    return RedirectResponse(url="/admin", status_code=303)


@app.get("/admin/delete_product", response_class=HTMLResponse)
async def delete_product_page(request: Request):
    if not is_admin(request):
        return RedirectResponse(url="/admin/login")
    products = get_products()
    return templates.TemplateResponse("delete_product.html", {"request": request, "products": products})


@app.post("/admin/delete_product")
async def delete_product_action(request: Request, product_id: int = Form(...)):
    if not is_admin(request):
        return RedirectResponse(url="/admin/login")
    delete_product(product_id)
    return RedirectResponse(url="/admin/delete_product", status_code=303)
