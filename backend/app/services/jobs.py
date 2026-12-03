from datetime import datetime, timezone
from sqlalchemy import select, func
from sqlalchemy.orm import Session
from ..models import Job, JobEvent, JobStatus

def event(db:Session, job:Job, kind:str, payload:dict|None=None):
    seq=db.scalar(select(func.max(JobEvent.sequence)).where(JobEvent.job_id==job.id)) or 0
    row=JobEvent(job=job,sequence=seq+1,type=kind,payload=payload or {}); db.add(row); return row

def cancel_job(db:Session, job:Job):
    if job.status in (JobStatus.SUCCEEDED,JobStatus.FAILED,JobStatus.CANCELLED): return False
    if job.status==JobStatus.QUEUED:
        job.status=JobStatus.CANCELLED; job.finished_at=datetime.now(timezone.utc); event(db,job,"job.cancelled")
    else:
        job.cancel_requested=True; job.status=JobStatus.CANCEL_REQUESTED; event(db,job,"job.cancel_requested")
    db.commit(); return True

def retry_job(db:Session, job:Job):
    if job.status not in (JobStatus.FAILED,JobStatus.CANCELLED) or job.attempt>=job.max_attempts: return False
    job.status=JobStatus.QUEUED; job.progress=0; job.error_code=None; job.error_message=None; job.cancel_requested=False; job.finished_at=None; event(db,job,"job.queued",{"retry":True}); db.commit(); return True
