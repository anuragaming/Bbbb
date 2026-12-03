import time
from datetime import datetime, timezone
from sqlalchemy import select
from ..config import get_settings
from ..db import SessionLocal
from ..models import Job, JobStatus
from ..services.jobs import event

def recover_orphaned_jobs(db=None):
    """Recover jobs left active when the single Local worker process stopped."""
    own=db is None; db=db or SessionLocal()
    try:
        rows=db.scalars(select(Job).where(Job.status.in_([JobStatus.RUNNING,JobStatus.CANCEL_REQUESTED]))).all()
        for job in rows:
            if job.cancel_requested or job.status==JobStatus.CANCEL_REQUESTED:
                job.status=JobStatus.CANCELLED; job.finished_at=datetime.now(timezone.utc); event(db,job,"job.cancelled",{"reason":"worker_restarted"})
            elif job.attempt < job.max_attempts:
                job.status=JobStatus.QUEUED; job.progress=0.0; event(db,job,"job.retrying",{"reason":"worker_restarted","attempt":job.attempt})
            else:
                job.status=JobStatus.FAILED; job.error_code="WORKER_INTERRUPTED"; job.error_message="The worker stopped before completing this job."; job.finished_at=datetime.now(timezone.utc); event(db,job,"job.failed",{"code":job.error_code})
        db.commit(); return len(rows)
    finally:
        if own: db.close()

def run_once(db=None):
    own=db is None; db=db or SessionLocal()
    try:
        job=db.scalar(select(Job).where(Job.status==JobStatus.QUEUED).order_by(Job.created_at).with_for_update(skip_locked=True).limit(1))
        if job is None: return False
        job.status=JobStatus.RUNNING; job.stage="M1_DEMO"; job.attempt+=1; job.started_at=datetime.now(timezone.utc); job.progress=0.05; event(db,job,"job.started",{"stage":job.stage}); db.commit()
        db.refresh(job)
        # The only built-in stage proves persistence and worker wiring; it performs no AI operation.
        if job.kind!="demo":
            job.status=JobStatus.FAILED; job.error_code="UNSUPPORTED_JOB_KIND"; job.error_message="No M1 handler is registered for this job kind."; event(db,job,"job.failed",{"code":job.error_code})
        elif job.cancel_requested:
            job.status=JobStatus.CANCELLED; event(db,job,"job.cancelled")
        else:
            job.progress=1.0; job.status=JobStatus.SUCCEEDED; event(db,job,"job.succeeded",{"result":"worker connectivity verified; no media inference performed"})
        job.finished_at=datetime.now(timezone.utc); db.commit(); return True
    finally:
        if own: db.close()
def main():
    recover_orphaned_jobs()
    while True:
        if not run_once(): time.sleep(get_settings().worker_poll_seconds)
if __name__=="__main__": main()
