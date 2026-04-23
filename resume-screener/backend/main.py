import os
import json
from fastapi import FastAPI, HTTPException
from fastapi.staticfiles import StaticFiles
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel
from typing import List, Dict

from ai_engine import AIEngine

app = FastAPI(title="AI Resume Assessor")

# Allow CORS for local dev
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_methods=["*"],
    allow_headers=["*"],
)

ai_engine = AIEngine()

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
DATA_DIR = os.path.join(BASE_DIR, "data")
ROLES_DIR = os.path.join(DATA_DIR, "roles")
RESUMES_DIR = os.path.join(DATA_DIR, "resumes")

# --- Schemas ---
class RoleDef(BaseModel):
    id: str
    title: str
    description: str

class CandidateDef(BaseModel):
    id: str
    name: str # extracted from first line
    text: str

class AssessmentResult(BaseModel):
    candidate_id: str
    role_id: str
    scorecard: dict

# --- Data Loaders ---
def load_roles() -> List[RoleDef]:
    roles = []
    if not os.path.exists(ROLES_DIR): return roles
    for filename in os.listdir(ROLES_DIR):
        if filename.endswith(".txt"):
            role_id = filename.replace(".txt", "")
            with open(os.path.join(ROLES_DIR, filename), "r") as f:
                content = f.read()
                title = content.splitlines()[0].replace("Title: ", "")
                roles.append(RoleDef(id=role_id, title=title, description=content))
    return roles

def load_candidates() -> List[CandidateDef]:
    cands = []
    if not os.path.exists(RESUMES_DIR): return cands
    for filename in os.listdir(RESUMES_DIR):
        if filename.endswith(".txt"):
            cand_id = filename.replace(".txt", "")
            with open(os.path.join(RESUMES_DIR, filename), "r") as f:
                content = f.read()
                name = content.splitlines()[0]
                cands.append(CandidateDef(id=cand_id, name=name, text=content))
    return cands

# --- API Routes ---
@app.get("/api/roles", response_model=List[RoleDef])
def get_roles():
    return load_roles()

@app.get("/api/candidates", response_model=List[CandidateDef])
def get_candidates():
    return load_candidates()

@app.post("/api/roles")
def add_role(role: RoleDef):
    with open(os.path.join(ROLES_DIR, f"{role.id}.txt"), "w") as f:
        f.write(f"Title: {role.title}\n\n{role.description}")
    return {"status": "ok"}

@app.post("/api/candidates")
def add_candidate(cand: CandidateDef):
    # Ensure name is at the top for the loader to work correctly
    file_content = f"{cand.name}\n\n{cand.text}"
    with open(os.path.join(RESUMES_DIR, f"{cand.id}.txt"), "w") as f:
        f.write(file_content)
    return {"status": "ok"}

@app.post("/api/assess/{role_id}/{candidate_id}", response_model=AssessmentResult)
def assess_candidate(role_id: str, candidate_id: str):
    roles = load_roles()
    cands = load_candidates()
    
    role = next((r for r in roles if r.id == role_id), None)
    cand = next((c for c in cands if c.id == candidate_id), None)
    
    if not role or not cand:
        raise HTTPException(status_code=404, detail="Role or Candidate not found")
        
    scorecard = ai_engine.assess(cand.text, role.title, role.description)
    
    return AssessmentResult(
        candidate_id=candidate_id,
        role_id=role_id,
        scorecard=scorecard
    )

@app.post("/api/assess_all")
def assess_all():
    roles = load_roles()
    candidates = load_candidates()
    
    results = {}
    for role in roles:
        results[role.id] = {}
        for cand in candidates:
            try:
                results[role.id][cand.id] = ai_engine.assess(cand.text, role.title, role.description)
            except Exception as e:
                # Log error and provide a fallback assessment for this specific candidate
                print(f"Error assessing candidate {cand.id} for role {role.id}: {e}")
                results[role.id][cand.id] = ai_engine._generate_mock_assessment(cand.text, role.title)
                
    return results

# Serve Frontend static files if directory exists
frontend_dir = os.path.join(os.path.dirname(BASE_DIR), "frontend")
if os.path.exists(frontend_dir):
    app.mount("/", StaticFiles(directory=frontend_dir, html=True), name="frontend")
