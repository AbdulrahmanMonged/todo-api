from fastapi import FastAPI, Request
from fastapi.responses import JSONResponse
from starlette.exceptions import HTTPException as StarletteHTTPException

from models import HealthModel
from routers import todo

app = FastAPI()

app.include_router(todo.router)


@app.exception_handler(StarletteHTTPException)
async def generic_envolope_exception(req: Request, exc: StarletteHTTPException):
    return JSONResponse(
        content={"message": exc.detail},
        status_code=exc.status_code,
    )


@app.get("/health", response_model=HealthModel)
async def health_fun():
    return {"status": "operational", "health": "healthy", "version": "v1"}


if __name__ == "__main__":
    import uvicorn

    uvicorn.run("main:app", reload=True)
