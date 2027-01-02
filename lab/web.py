"""Local learner API. Session truth is retained server-side until reveal."""

from pathlib import Path

from fastapi import Body, FastAPI, HTTPException
from fastapi.responses import FileResponse

from .session import LessonStore


app = FastAPI(title="BLACK BOX Lab")
store = LessonStore()
PAGE = Path(__file__).parent / "ui" / "index.html"


def public_call(method, *args):
    try:
        return method(*args)
    except KeyError as exc:
        raise HTTPException(status_code=404, detail="lesson not found") from exc
    except ValueError as exc:
        raise HTTPException(status_code=400, detail=str(exc)) from exc


@app.get("/")
def home():
    return FileResponse(PAGE)


@app.post("/api/lessons")
def create_lesson(seed: int = 0, scenario: str = "standard"):
    if scenario == "ambiguity":
        return store.create_ambiguity_lesson(seed)
    if scenario == "four":
        return store.create_four_world_lesson(seed)
    if scenario != "standard":
        raise HTTPException(status_code=400, detail="unknown scenario")
    return store.create_lesson(seed)


@app.get("/api/lessons/{token}")
def lesson_state(token: str):
    return public_call(store.state, token)


@app.get("/api/lessons/{token}/recommend")
def recommend(token: str):
    return public_call(store.recommend, token)


@app.post("/api/lessons/{token}/probe")
def submit_probe(token: str, probe: dict = Body(...)):
    return public_call(store.submit_probe, token, probe)


@app.post("/api/lessons/{token}/predict")
def predict(token: str, probe: dict = Body(...)):
    return public_call(store.predict, token, probe)


@app.get("/api/lessons/{token}/limit")
def advise_limit(token: str):
    return public_call(store.advise_limit, token)


@app.post("/api/lessons/{token}/reveal")
def reveal(token: str):
    return public_call(store.reveal, token)
