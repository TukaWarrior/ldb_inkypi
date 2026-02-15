from fastapi import APIRouter
from fastapi.responses import PlainTextResponse
from ldb_inkypi.api.handlers import hello_handler

router = APIRouter()

@router.get("/", response_class=PlainTextResponse)
async def root():
    return hello_handler()
