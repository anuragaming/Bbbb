from datetime import datetime
from pydantic import BaseModel, ConfigDict, Field, field_validator
from .models import JobStatus
class ProjectCreate(BaseModel):
    name: str=Field(min_length=1,max_length=120); description: str|None=Field(default=None,max_length=4000)
    @field_validator("name")
    @classmethod
    def nonblank_name(cls,value):
        if not value.strip(): raise ValueError("Name must contain a visible character")
        return value.strip()
class ProjectPatch(BaseModel): name: str|None=Field(default=None,min_length=1,max_length=120); description: str|None=Field(default=None,max_length=4000)
class ProjectOut(BaseModel): model_config=ConfigDict(from_attributes=True); id:str=Field(serialization_alias="project_id"); workspace_id:str; name:str; description:str|None; status:str; revision:int; created_at:datetime; updated_at:datetime
class SettingsPatch(BaseModel): source_locale:str|None=None; target_locales:list[str]=Field(default_factory=list); preferences:dict=Field(default_factory=dict)
class SettingsOut(BaseModel): model_config=ConfigDict(from_attributes=True); project_id:str; version:int; source_locale:str|None; target_locales:list[str]; preferences:dict
class AssetOut(BaseModel): model_config=ConfigDict(from_attributes=True); id:str=Field(serialization_alias="asset_id"); project_id:str; filename:str; media_type:str; size_bytes:int; sha256:str; import_state:str; metadata_json:dict; created_at:datetime
class JobCreate(BaseModel): kind:str=Field(default="demo",min_length=1,max_length=80); payload:dict=Field(default_factory=dict)
class JobOut(BaseModel): model_config=ConfigDict(from_attributes=True); id:str=Field(serialization_alias="job_id"); project_id:str; kind:str; stage:str; status:JobStatus; progress:float; event_cursor:int; attempt:int; max_attempts:int; error_code:str|None; error_message:str|None; created_at:datetime; updated_at:datetime; started_at:datetime|None; finished_at:datetime|None
class JobEventOut(BaseModel): model_config=ConfigDict(from_attributes=True); sequence:int; type:str; payload:dict; created_at:datetime
class HealthOut(BaseModel): status:str; database:str
