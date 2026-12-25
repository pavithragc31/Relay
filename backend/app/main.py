
from fastapi import FastAPI, HTTPException
from uuid import uuid4

from app.workflows.schemas import WorkflowCreate

app = FastAPI(
    title="RELAY API",
    description="Distributed Workflow and AI Agent Orchestration Platform",
    version="0.2.0"
)

# Temporary in-memory storage
workflows = {}


@app.get("/")
def home():
    return {
        "project": "RELAY",
        "message": "Welcome to Relay!",
        "status": "running"
    }


@app.get("/health")
def health():
    return {"status": "healthy"}


# Create a workflow
@app.post("/workflows", status_code=201)
def create_workflow(workflow: WorkflowCreate):

    workflow_id = str(uuid4())

    new_workflow = {
        "id": workflow_id,
        "name": workflow.name,
        "description": workflow.description,
        "status": "created"
    }

    workflows[workflow_id] = new_workflow

    return new_workflow


# Get all workflows
@app.get("/workflows")
def get_workflows():

    return list(workflows.values())


# Get one workflow
@app.get("/workflows/{workflow_id}")
def get_workflow(workflow_id: str):

    if workflow_id not in workflows:
        raise HTTPException(
            status_code=404,
            detail="Workflow not found"
        )

    return workflows[workflow_id]


# Delete a workflow
@app.delete("/workflows/{workflow_id}")
def delete_workflow(workflow_id: str):

    if workflow_id not in workflows:
        raise HTTPException(
            status_code=404,
            detail="Workflow not found"
        )

    del workflows[workflow_id]

    return {"message": "Workflow deleted successfully"}
