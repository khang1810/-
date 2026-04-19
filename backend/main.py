
"""
Key Ward HUB — AI Assistant Backend
FastAPI + LangGraph + CopilotKit

Start:
    uvicorn app.main:app --reload --port 8000

Test health:
    curl http://localhost:8000/health
    → {"status": "ok"}

Frontend connects to:
    http://localhost:8000/copilotkit
"""

import logging
from contextlib import asynccontextmanager
from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from ag_ui_langgraph import add_langgraph_fastapi_endpoint
from fastapi.responses import StreamingResponse


logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s  %(name)s  %(levelname)s  %(message)s",
)
logger = logging.getLogger(__name__)


@asynccontextmanager
async def lifespan(app: FastAPI):
    logger.info(f"Starting Key Ward HUB backend")



    yield
    logger.info("Shutting down")


def create_app() -> FastAPI:

    app = FastAPI(
        title="Key Ward HUB — AI Assistant",
        description="LangGraph wizard agent + CopilotKit gateway",
        version="1.0.0",
        lifespan=lifespan,
    )

    # CORS — allow the frontend origin
    app.add_middleware(
        CORSMiddleware,
        allow_origins=["*"],
        allow_credentials=True,
        allow_methods=["*"],
        allow_headers=["*"],
    )

    from backend.graph.flow import build_graph


    graph = build_graph()
    from copilotkit import LangGraphAGUIAgent
    copilotkit_agent = LangGraphAGUIAgent(
        name="default",
        description=(
            "Guided wizard for Key Ward HUB. "
            "Helps users copy, create, and edit Apache Superset dashboards "
            "through step-by-step visual wizards."
        ),
        graph=graph,
    )
    @app.get("/debug-stream")
    async def debug_stream():
        async def generator():
            async for chunk in graph.astream({
                "messages": [
                    {"role": "user", "content": "test error"}
                ]
            },
            config={
                "configurable": {
                    "thread_id": "debug-thread"
                }
            }):
                yield str(chunk)

        return StreamingResponse(generator(), media_type="text/plain")


    # CopilotKit AG-UI gateway — frontend connects here
    add_langgraph_fastapi_endpoint(app=app, agent=copilotkit_agent, path="/")
    return app

app = create_app()