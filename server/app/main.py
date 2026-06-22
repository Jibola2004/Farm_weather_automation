from fastapi import FastAPI,Request
from app.core.database import engine
from app.core.database import Base


from fastapi.exceptions import RequestValidationError
from fastapi.responses import JSONResponse


app  = FastAPI()
#app.include_router(router)

Base.metadata.create_all(bind=engine)

@app.exception_handler(RequestValidationError)
async def validation_exception_handler(
    request: Request,
    exc: RequestValidationError,
):
    return JSONResponse(
        status_code=422,
        content={
            "success": False,
            "message": "Validation failed",
            "errors": exc.errors(),
        },
    )

@app.get('/')
def root():
    return {"message":"API is working"}
