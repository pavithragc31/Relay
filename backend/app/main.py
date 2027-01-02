from uuid import UUID

from app.workers.workflow_worker import execute_workflow_task
from fastapi import FastAPI, Depends, HTTPException
from sqlalchemy.orm import Session

from app.database.database import get_db
from app.workflows.models import Workflow
from app.workflows.schemas import WorkflowCreate, WorkflowResponse
from app.workflows.execution_models import WorkflowExecution
from app.workflows.execution_schemas import WorkflowExecutionResponse

app = FastAPI(
    title="RELAY API",
    description="Distributed Workflow and AI Agent Orchestration Platform",
    version="0.3.0"
)


@app.get("/")
def home():
    return {
        "project": "RELAY",
        "message": "Distributed Workflow and AI Agent Orchestration Platform",
        "status": "running"
    }


@app.get("/health")
def health():
    return {"status": "healthy"}


# CREATE WORKFLOW
@app.post(
    "/workflows",
    response_model=WorkflowResponse,
    status_code=201
)
def create_workflow(
    workflow: WorkflowCreate,
    db: Session = Depends(get_db)
):
    new_workflow = Workflow(
        name=workflow.name,
        description=workflow.description
    )

    db.add(new_workflow)
    db.commit()
    db.refresh(new_workflow)
    execute_workflow_task.delay(str(execution.id))

    return new_workflow


# GET ALL WORKFLOWS
@app.get("/workflows", response_model=list[WorkflowResponse])
def get_workflows(db: Session = Depends(get_db)):
    workflows = db.query(Workflow).all()

    return workflows


# GET ONE WORKFLOW
@app.get("/workflows/{workflow_id}", response_model=WorkflowResponse)
def get_workflow(workflow_id: UUID, db: Session = Depends(get_db)):

    workflow = db.query(Workflow).filter(
        Workflow.id == workflow_id
    ).first()

    if workflow is None:
        raise HTTPException(
            status_code=404,
            detail="Workflow not found"
        )

    return workflow


# DELETE WORKFLOW
@app.delete("/workflows/{workflow_id}")
def delete_workflow(workflow_id: UUID, db: Session = Depends(get_db)):

    workflow = db.query(Workflow).filter(
        Workflow.id == workflow_id
    ).first()

    if workflow is None:
        raise HTTPException(
            status_code=404,
            detail="Workflow not found"
        )

    db.delete(workflow)
    db.commit()

    return {
        "message": "Workflow deleted successfully",
        "id": str(workflow_id)
    }
# START WORKFLOW EXECUTION
@app.post(
    "/workflows/{workflow_id}/execute",
    response_model=WorkflowExecutionResponse,
    status_code=201
)
def execute_workflow(
    workflow_id: UUID,
    db: Session = Depends(get_db)
):
    # Check whether the workflow exists
    workflow = db.query(Workflow).filter(
        Workflow.id == workflow_id
    ).first()

    if workflow is None:
        raise HTTPException(
            status_code=404,
            detail="Workflow not found"
        )

    # Create a new execution record
    execution = WorkflowExecution(
        workflow_id=workflow_id,
        status="pending"
    )

    db.add(execution)
    db.commit()
    db.refresh(execution)

    return execution


# GET WORKFLOW EXECUTION HISTORY
@app.get(
    "/workflows/{workflow_id}/executions",
    response_model=list[WorkflowExecutionResponse]
)
def get_workflow_executions(
    workflow_id: UUID,
    db: Session = Depends(get_db)
):
    # Check whether the workflow exists
    workflow = db.query(Workflow).filter(
        Workflow.id == workflow_id
    ).first()

    if workflow is None:
        raise HTTPException(
            status_code=404,
            detail="Workflow not found"
        )

    # Retrieve execution history
    executions = db.query(WorkflowExecution).filter(
        WorkflowExecution.workflow_id == workflow_id
    ).order_by(
        WorkflowExecution.created_at.desc()
    ).all()

    return executions