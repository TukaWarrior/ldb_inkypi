from fastapi import FastAPI
from ldb_inkypi.api.routes import router

app = FastAPI(title="ldb_inkypi")

app.include_router(router)
