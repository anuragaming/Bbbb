def test_job_worker_lifecycle_and_events(client):
    from app.worker.runner import run_once
    p=client.post('/api/v1/projects',json={'name':'Job test'}).json()
    j=client.post(f"/api/v1/projects/{p['project_id']}/jobs",json={'kind':'demo'}).json()
    assert j['status']=='QUEUED'
    assert run_once() is True
    result=client.get(f"/api/v1/jobs/{j['job_id']}").json()
    assert result['status']=='SUCCEEDED' and result['progress']==1.0 and result['attempt']==1
    events=client.get(f"/api/v1/jobs/{j['job_id']}/events").json()
    assert [x['type'] for x in events]==['job.queued','job.started','job.succeeded']
    assert run_once() is False

def test_cancel_queued_job(client):
    p=client.post('/api/v1/projects',json={'name':'Cancel'}).json()
    j=client.post(f"/api/v1/projects/{p['project_id']}/jobs",json={'kind':'demo'}).json()
    result=client.post(f"/api/v1/jobs/{j['job_id']}/cancel").json()
    assert result['status']=='CANCELLED'

def test_worker_restart_recovers_in_progress_job(client):
    import app.worker.runner as worker
    from app.models import Job, JobStatus
    p=client.post('/api/v1/projects',json={'name':'Recovery'}).json()
    j=client.post(f"/api/v1/projects/{p['project_id']}/jobs",json={'kind':'demo'}).json()
    with worker.SessionLocal() as db:
        row=db.get(Job,j['job_id']); row.status=JobStatus.RUNNING; row.attempt=1; db.commit()
    assert worker.recover_orphaned_jobs()==1
    assert client.get(f"/api/v1/jobs/{j['job_id']}").json()['status']=='QUEUED'
