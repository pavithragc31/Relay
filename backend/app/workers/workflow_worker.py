
from app.queue.celery_app import celery_app
from datetime import datetime, timezone

from app.database.database import SessionLocal
from app.workflows.models import Workflow
from app.workflows.execution_models import WorkflowExecution


def process_workflow_execution(execution_id):
    db = SessionLocal()

    try:
        # 1. Find the execution in the database
        execution = db.query(WorkflowExecution).filter(
            WorkflowExecution.id == execution_id
        ).first()

        if execution is None:
            print(f"Execution {execution_id} not found")
            return

        # 2. Mark execution as running
        execution.status = "running"
        execution.started_at = datetime.now(timezone.utc)
        db.commit()

        print(f"Execution {execution_id} started")

        # 3. Perform a placeholder workflow task
        print("Processing workflow task...")
        
        # 4. Mark execution as completed
        execution.status = "completed"
        execution.finished_at = datetime.now(timezone.utc)
        db.commit()

        print(f"Execution {execution_id} completed")

    except Exception as error:
        db.rollback()

        try:
            execution = db.query(WorkflowExecution).filter(
                WorkflowExecution.id == execution_id
            ).first()

            if execution is not None:
                execution.status = "failed"
                execution.finished_at = datetime.now(timezone.utc)
                execution.error_message = str(error)
                db.commit()

        except Exception:
            db.rollback()

        print(f"Execution failed: {error}")

    finally:
        db.close()
@celery_app.task(name="relay.process_workflow_execution")
def execute_workflow_task(execution_id: str):
    process_workflow_execution(execution_id)