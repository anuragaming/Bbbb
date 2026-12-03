from fastapi import APIRouter, Depends, File, HTTPException, UploadFile
from fastapi.responses import FileResponse
from sqlalchemy import select
from sqlalchemy.orm import Session
from ..db import get_db
from ..models import Artifact, Asset, Job, JobEvent, JobStatus, LOCAL_WORKSPACE_ID, MediaMetadata, Project, ProjectSetting
from ..schemas import AssetOut, JobCreate, JobEventOut, JobOut, ProjectCreate, ProjectOut, ProjectPatch, SettingsOut, SettingsPatch
from ..services.jobs import cancel_job, event, retry_job
from ..services.media import delete_stored, store_upload, stored_path
router=APIRouter(prefix="/api/v1")
@router.get("/projects",response_model=list[ProjectOut])
def projects(db:Session=Depends(get_db)): return db.scalars(select(Project).order_by(Project.created_at.desc())).all()
@router.post("/projects",response_model=ProjectOut,status_code=201)
def create_project(data:ProjectCreate,db:Session=Depends(get_db)):
    p=Project(workspace_id=LOCAL_WORKSPACE_ID,name=data.name,description=data.description); db.add(p); db.flush(); db.add(ProjectSetting(project_id=p.id,version=1,target_locales=[],preferences={})); db.commit(); db.refresh(p); return p
@router.get("/projects/{project_id}",response_model=ProjectOut)
def get_project(project_id:str,db:Session=Depends(get_db)): return _project(db,project_id)
@router.patch("/projects/{project_id}",response_model=ProjectOut)
def patch_project(project_id:str,data:ProjectPatch,db:Session=Depends(get_db)):
    p=_project(db,project_id)
    updates=data.model_dump(exclude_unset=True)
    if updates.get("name", "not-supplied") is None: raise HTTPException(422,"Project name cannot be null")
    if not updates: return p
    for k,v in updates.items(): setattr(p,k,v)
    p.revision+=1; db.commit(); db.refresh(p); return p
@router.delete("/projects/{project_id}",status_code=204)
def delete_project(project_id:str,db:Session=Depends(get_db)):
    p=_project(db,project_id)
    keys=[a.original_artifact.storage_key for a in p.assets]
    db.delete(p); db.commit()
    for key in keys:
        try: delete_stored(key)
        except OSError: pass
@router.get("/projects/{project_id}/settings",response_model=SettingsOut)
def get_settings(project_id:str,db:Session=Depends(get_db)):
    _project(db,project_id); return db.scalar(select(ProjectSetting).where(ProjectSetting.project_id==project_id).order_by(ProjectSetting.version.desc()).limit(1))
@router.patch("/projects/{project_id}/settings",response_model=SettingsOut)
def patch_settings(project_id:str,data:SettingsPatch,db:Session=Depends(get_db)):
    _project(db,project_id); s=db.scalar(select(ProjectSetting).where(ProjectSetting.project_id==project_id).order_by(ProjectSetting.version.desc()).limit(1))
    values={"source_locale":s.source_locale,"target_locales":s.target_locales,"preferences":s.preferences}; values.update(data.model_dump(exclude_unset=True))
    newer=ProjectSetting(project_id=project_id,version=s.version+1,**values); db.add(newer); db.commit(); db.refresh(newer); return newer
@router.get("/projects/{project_id}/assets",response_model=list[AssetOut])
def list_assets(project_id:str,db:Session=Depends(get_db)):
    _project(db,project_id); return db.scalars(select(Asset).where(Asset.project_id==project_id).order_by(Asset.created_at.desc())).all()
@router.post("/projects/{project_id}/assets",response_model=AssetOut,status_code=201)
async def import_asset(project_id:str,file:UploadFile=File(...),db:Session=Depends(get_db)):
    _project(db,project_id); values=await store_upload(file); metadata=values.pop("metadata_json")
    artifact=Artifact(project_id=project_id,storage_key=values.pop("storage_key"),media_type=values.pop("media_type"),size_bytes=values.pop("size_bytes"),sha256=values.pop("sha256"))
    a=Asset(project_id=project_id,filename=values["filename"],original_artifact=artifact,media_metadata=MediaMetadata(data_json=metadata)); db.add(a)
    try: db.commit(); db.refresh(a); return a
    except Exception:
        db.rollback()
        from ..services.media import delete_stored
        delete_stored(artifact.storage_key); raise
@router.get("/assets/{asset_id}",response_model=AssetOut)
def get_asset(asset_id:str,db:Session=Depends(get_db)): return _asset(db,asset_id)
@router.get("/assets/{asset_id}/content")
def asset_content(asset_id:str,db:Session=Depends(get_db)):
    a=_asset(db,asset_id); path=stored_path(a.original_artifact.storage_key)
    if not path.is_file(): raise HTTPException(404,"Asset content is unavailable")
    return FileResponse(path,media_type=a.media_type,filename=a.filename)
@router.delete("/assets/{asset_id}",status_code=204)
def remove_asset(asset_id:str,db:Session=Depends(get_db)):
    a=_asset(db,asset_id); artifact=a.original_artifact; key=artifact.storage_key; db.delete(a); db.delete(artifact); db.commit(); delete_stored(key)
@router.post("/projects/{project_id}/jobs",response_model=JobOut,status_code=202)
def create_job(project_id:str,data:JobCreate,db:Session=Depends(get_db)):
    _project(db,project_id); j=Job(project_id=project_id,kind=data.kind,payload=data.payload,stage="QUEUED",status=JobStatus.QUEUED); db.add(j); db.flush(); event(db,j,"job.queued",{"stage":j.stage}); db.commit(); db.refresh(j); return j
@router.get("/projects/{project_id}/jobs",response_model=list[JobOut])
def list_jobs(project_id:str,db:Session=Depends(get_db)):
    _project(db,project_id); return db.scalars(select(Job).where(Job.project_id==project_id).order_by(Job.created_at.desc())).all()
@router.get("/jobs/{job_id}",response_model=JobOut)
def get_job(job_id:str,db:Session=Depends(get_db)): return _job(db,job_id)
@router.get("/jobs/{job_id}/events",response_model=list[JobEventOut])
def job_events(job_id:str,after:int=0,db:Session=Depends(get_db)):
    _job(db,job_id); return db.scalars(select(JobEvent).where(JobEvent.job_id==job_id,JobEvent.sequence>after).order_by(JobEvent.sequence)).all()
@router.post("/jobs/{job_id}/cancel",response_model=JobOut)
def cancel(job_id:str,db:Session=Depends(get_db)):
    j=_job(db,job_id); cancel_job(db,j); db.refresh(j); return j
@router.post("/jobs/{job_id}/retry",response_model=JobOut)
def retry(job_id:str,db:Session=Depends(get_db)):
    j=_job(db,job_id)
    if not retry_job(db,j): raise HTTPException(409,"Job is not retryable")
    db.refresh(j); return j
def _project(db,id):
    obj=db.get(Project,id)
    if obj is None: raise HTTPException(404,"Project not found")
    return obj
def _asset(db,id):
    obj=db.get(Asset,id)
    if obj is None: raise HTTPException(404,"Asset not found")
    return obj
def _job(db,id):
    obj=db.get(Job,id)
    if obj is None: raise HTTPException(404,"Job not found")
    return obj
