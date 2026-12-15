
from fastapi import FastAPI, HTTPException, Request
from pydantic import BaseModel, Field

app = FastAPI(
    title="QuickNotes API",
    description="A mini Notes management application",
    version="1.0.0"
)


class NoteCreate(BaseModel):
    title: str = Field(min_length=1, max_length=100)
    content: str = Field(min_length=1)


@app.get("/")
def home():
    return {"message": "Welcome to QuickNotes API"}


@app.get("/health")
def health():
    return {"status": "healthy"}


@app.post("/notes", status_code=201)
def create_note(note: NoteCreate, request: Request):
    notes = request.app.state.notes

    new_note = {
        "id": max(
            (item["id"] for item in notes),
            default=0
        ) + 1,
        "title": note.title,
        "content": note.content
    }

    notes.append(new_note)
    return new_note


@app.get("/notes")
def get_notes(request: Request):
    return request.app.state.notes


@app.get("/notes/{note_id}")
def get_note(note_id: int, request: Request):
    for note in request.app.state.notes:
        if note["id"] == note_id:
            return note

    raise HTTPException(status_code=404, detail="Note not found")


@app.delete("/notes/{note_id}")
def delete_note(note_id: int, request: Request):
    notes = request.app.state.notes

    for note in notes:
        if note["id"] == note_id:
            notes.remove(note)
            return {"message": "Note deleted successfully"}

    raise HTTPException(status_code=404, detail="Note not found")


@app.on_event("startup")
def initialize_notes():
    app.state.notes = []
