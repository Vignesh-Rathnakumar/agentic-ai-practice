from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from api.jobs import router as jobs_router
from api.approvals import router as approvals_router
from api.websocket import router as ws_router
from core.database import init_db
from prometheus_client import make_asgi_app

app = FastAPI(title="Multi-Agent Platform")

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_methods=["*"],
    allow_headers=["*"],
)

app.include_router(jobs_router,      prefix="/api/jobs")
app.include_router(approvals_router, prefix="/api/approvals")
app.include_router(ws_router,        prefix="/ws")

metrics_app = make_asgi_app()
app.mount("/metrics", metrics_app)

@app.on_event("startup")
async def startup():
    init_db()

@app.get("/health")
def health():
    return {"status": "ok"}
