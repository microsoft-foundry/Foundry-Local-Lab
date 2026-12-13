from contextlib import asynccontextmanager
from pathlib import Path

from agents.editor.editor import EditorResponseError
from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from fastapi.responses import StreamingResponse
from fastapi.staticfiles import StaticFiles
from foundry_config import close
from orchestrator import Task, create, error_message

base = Path(__file__).resolve().parent
ui_dir = base.parent.parent / "ui"

@asynccontextmanager
async def lifespan(app):
    try:
        yield
    finally:
        close()


app = FastAPI(lifespan=lifespan)

app.add_middleware(
    CORSMiddleware,
    # Local-only workshop demo — allow any origin for localhost testing
    allow_origins=["*"],
    allow_methods=["*"],
    allow_headers=["*"],
)


@app.post("/api/article")
async def create_article(task: Task):
    def stream():
        try:
            yield from create(task.research, task.products, task.assignment)
        except EditorResponseError as exc:
            yield error_message(exc)

    return StreamingResponse(
        stream(),
        media_type="text/event-stream",
    )


# Serve the shared UI as static files (must be mounted last so the
# /api route takes priority).
if ui_dir.is_dir():
    app.mount("/", StaticFiles(directory=str(ui_dir), html=True), name="ui")
