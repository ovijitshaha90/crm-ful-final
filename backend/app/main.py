from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from app.middleware import CustomResponseMiddleware
from app.database import Base, engine
from app.routes import auth_routes, post_category_routes, post_routes, districts_routes, thanas_routes, referrals_routes, users_routes, callerinfos_routes, camps_routes, groups_routes

Base.metadata.create_all(bind=engine)

app = FastAPI(  title="Your API Title",
    version="1.0.0",  # ✅ Required
    openapi_version="3.1.0")
# Allow CORS for frontend dev server
origins = [
    "http://localhost:5173",  # Vite (Vue/React) dev server
    "http://127.0.0.1:5173",
    "http://localhost:8080",
    "http://127.0.0.1:8080",
    "https://nextstopinovation.com",
    "https://www.nextstopinovation.com"
]
app.add_middleware(CustomResponseMiddleware)
app.add_middleware(
    CORSMiddleware,
    allow_origins=origins,          # or ["*"] to allow all (not recommended for production)
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

app.include_router(auth_routes.router, prefix="/auth", tags=["Auth"])
app.include_router(post_routes.router, prefix="/post", tags=["Post"])
app.include_router(post_category_routes.router, prefix="/post/category", tags=["Category"])
app.include_router(districts_routes.router, prefix="/districts", tags=["Districts"])
app.include_router(thanas_routes.router, prefix="/thanas", tags=["Thanas"])
app.include_router(referrals_routes.router, prefix="/referrals", tags=["Referrals"])
app.include_router(users_routes.router, prefix="/users", tags=["Users"])
app.include_router(groups_routes.router, prefix="/groups", tags=["Groups"])
app.include_router(camps_routes.router, prefix="/camps", tags=["Camps"])
app.include_router(callerinfos_routes.router, prefix="/callerinfos", tags=["Callerinfo"])