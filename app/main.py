from fastapi import FastAPI
from fastapi.staticfiles import StaticFiles

from app.routers.categories import router as categories_router
from app.routers.products import router as products_router
from app.routers.users import router as users_router
from app.routers.reviews import router as reviews_router
from app.routers.cart import router as cart_router
from app.routers.orders import router as orders_router

# Создаем приложение FastAPI
app = FastAPI(
    title="FastAPI Интернет-магазин",
    version="0.1.0"
)

# Монтирование подприложения для обслуживания статических файлов
app.mount("/media", StaticFiles(directory="media"), name="media")

# Подключаем маршруты категорий
app.include_router(categories_router)
app.include_router(products_router)
app.include_router(users_router)
app.include_router(reviews_router)
app.include_router(cart_router)
app.include_router(orders_router)

# Корневой эндпоинт для проверки
@app.get("/")
async def root():
    """
    Корневой маршрут, подтверждающий, что API работает
    """
    return {"message": "Добро пожаловать в API Интернет-магазина"}