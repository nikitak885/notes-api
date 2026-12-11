from fastapi import FastAPI, Request
from fastapi.responses import JSONResponse

from app.api.routes import health, notes
from app.exceptions import NotFoundError


def create_app() -> FastAPI:
    app = FastAPI(title="Notes API", version="1.0.0")

    app.include_router(health.router)
    app.include_router(notes.router)

    @app.exception_handler(NotFoundError)
    async def not_found_handler(request: Request, exc: NotFoundError):
        return JSONResponse(status_code=404, content={"detail": str(exc)})

    return app


app = create_app()