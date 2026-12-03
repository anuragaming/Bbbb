import enum, uuid
from datetime import datetime, timezone
from sqlalchemy import Boolean, DateTime, Enum, ForeignKey, Integer, String, Text, UniqueConstraint, JSON
from sqlalchemy.orm import Mapped, mapped_column, relationship
from .db import Base, UTCDateTime

def now(): return datetime.now(timezone.utc)
def uid(): return str(uuid.uuid4())
LOCAL_WORKSPACE_ID="00000000-0000-0000-0000-000000000001"
class JobStatus(str, enum.Enum):
    PENDING="PENDING"; QUEUED="QUEUED"; RUNNING="RUNNING"; RETRYING="RETRYING"; SUCCEEDED="SUCCEEDED"; FAILED="FAILED"; CANCEL_REQUESTED="CANCEL_REQUESTED"; CANCELLED="CANCELLED"
class Workspace(Base):
    __tablename__="workspaces"
    id: Mapped[str]=mapped_column(String(36), primary_key=True)
    display_name: Mapped[str]=mapped_column(String(120), nullable=False)
    created_at: Mapped[datetime]=mapped_column(UTCDateTime(), default=now, nullable=False)
    projects=relationship("Project", back_populates="workspace")
class Project(Base):
    __tablename__="projects"
    id: Mapped[str]=mapped_column(String(36), primary_key=True, default=uid)
    workspace_id: Mapped[str]=mapped_column(ForeignKey("workspaces.id", ondelete="CASCADE"), index=True, nullable=False, default=LOCAL_WORKSPACE_ID)
    name: Mapped[str]=mapped_column(String(120), nullable=False)
    description: Mapped[str|None]=mapped_column(Text)
    status: Mapped[str]=mapped_column(String(24), default="ACTIVE", nullable=False)
    revision: Mapped[int]=mapped_column(Integer, default=1, nullable=False)
    created_at: Mapped[datetime]=mapped_column(UTCDateTime(), default=now, nullable=False)
    updated_at: Mapped[datetime]=mapped_column(UTCDateTime(), default=now, onupdate=now, nullable=False)
    assets=relationship("Asset", back_populates="project", cascade="all, delete-orphan")
    workspace=relationship("Workspace", back_populates="projects")
    artifacts=relationship("Artifact", back_populates="project", cascade="all, delete-orphan")
    jobs=relationship("Job", back_populates="project", cascade="all, delete-orphan")
    settings=relationship("ProjectSetting", back_populates="project", order_by="ProjectSetting.version", cascade="all, delete-orphan")
class ProjectSetting(Base):
    __tablename__="project_settings"
    project_id: Mapped[str]=mapped_column(ForeignKey("projects.id", ondelete="CASCADE"), primary_key=True)
    version: Mapped[int]=mapped_column(Integer, primary_key=True)
    source_locale: Mapped[str|None]=mapped_column(String(35))
    target_locales: Mapped[list]=mapped_column(JSON, default=list, nullable=False)
    preferences: Mapped[dict]=mapped_column(JSON, default=dict, nullable=False)
    project=relationship("Project", back_populates="settings")
class Artifact(Base):
    __tablename__="artifacts"
    id: Mapped[str]=mapped_column(String(36), primary_key=True, default=uid)
    project_id: Mapped[str]=mapped_column(ForeignKey("projects.id", ondelete="CASCADE"), index=True)
    storage_key: Mapped[str]=mapped_column(String(80), unique=True, nullable=False)
    role: Mapped[str]=mapped_column(String(32), default="ORIGINAL_MEDIA", nullable=False)
    status: Mapped[str]=mapped_column(String(24), default="READY", nullable=False)
    media_type: Mapped[str]=mapped_column(String(100), nullable=False)
    size_bytes: Mapped[int]=mapped_column(Integer, nullable=False)
    sha256: Mapped[str]=mapped_column(String(64), index=True, nullable=False)
    created_at: Mapped[datetime]=mapped_column(UTCDateTime(), default=now, nullable=False)
    project=relationship("Project", back_populates="artifacts")
class Asset(Base):
    __tablename__="assets"
    id: Mapped[str]=mapped_column(String(36), primary_key=True, default=uid)
    project_id: Mapped[str]=mapped_column(ForeignKey("projects.id", ondelete="CASCADE"), index=True)
    original_artifact_id: Mapped[str]=mapped_column(ForeignKey("artifacts.id", ondelete="CASCADE"), unique=True, nullable=False)
    filename: Mapped[str]=mapped_column(String(255), nullable=False)
    import_state: Mapped[str]=mapped_column(String(24), default="READY", nullable=False)
    created_at: Mapped[datetime]=mapped_column(UTCDateTime(), default=now, nullable=False)
    project=relationship("Project", back_populates="assets")
    original_artifact=relationship("Artifact")
    media_metadata=relationship("MediaMetadata", back_populates="asset", uselist=False, cascade="all, delete-orphan")
    @property
    def media_type(self): return self.original_artifact.media_type
    @property
    def size_bytes(self): return self.original_artifact.size_bytes
    @property
    def sha256(self): return self.original_artifact.sha256
    @property
    def metadata_json(self): return self.media_metadata.data_json if self.media_metadata else {}
class MediaMetadata(Base):
    __tablename__="media_metadata"
    asset_id: Mapped[str]=mapped_column(ForeignKey("assets.id", ondelete="CASCADE"), primary_key=True)
    data_json: Mapped[dict]=mapped_column(JSON, default=dict, nullable=False)
    asset=relationship("Asset", back_populates="media_metadata")
class Job(Base):
    __tablename__="jobs"
    id: Mapped[str]=mapped_column(String(36), primary_key=True, default=uid)
    project_id: Mapped[str]=mapped_column(ForeignKey("projects.id", ondelete="CASCADE"), index=True)
    kind: Mapped[str]=mapped_column(String(80), nullable=False)
    stage: Mapped[str]=mapped_column(String(80), nullable=False)
    status: Mapped[JobStatus]=mapped_column(Enum(JobStatus, native_enum=False), default=JobStatus.QUEUED, index=True, nullable=False)
    progress: Mapped[float]=mapped_column(default=0.0, nullable=False)
    attempt: Mapped[int]=mapped_column(Integer, default=0, nullable=False)
    max_attempts: Mapped[int]=mapped_column(Integer, default=3, nullable=False)
    payload: Mapped[dict]=mapped_column(JSON, default=dict, nullable=False)
    error_code: Mapped[str|None]=mapped_column(String(80))
    error_message: Mapped[str|None]=mapped_column(Text)
    cancel_requested: Mapped[bool]=mapped_column(Boolean, default=False, nullable=False)
    created_at: Mapped[datetime]=mapped_column(UTCDateTime(), default=now, nullable=False)
    updated_at: Mapped[datetime]=mapped_column(UTCDateTime(), default=now, onupdate=now, nullable=False)
    started_at: Mapped[datetime|None]=mapped_column(UTCDateTime())
    finished_at: Mapped[datetime|None]=mapped_column(UTCDateTime())
    project=relationship("Project", back_populates="jobs")
    events=relationship("JobEvent", back_populates="job", cascade="all, delete-orphan", order_by="JobEvent.sequence")
    @property
    def event_cursor(self): return self.events[-1].sequence if self.events else 0
class JobEvent(Base):
    __tablename__="job_events"
    __table_args__=(UniqueConstraint("job_id","sequence"),)
    id: Mapped[str]=mapped_column(String(36), primary_key=True, default=uid)
    job_id: Mapped[str]=mapped_column(ForeignKey("jobs.id", ondelete="CASCADE"), index=True)
    sequence: Mapped[int]=mapped_column(Integer, nullable=False)
    type: Mapped[str]=mapped_column(String(80), nullable=False)
    payload: Mapped[dict]=mapped_column(JSON, default=dict, nullable=False)
    created_at: Mapped[datetime]=mapped_column(UTCDateTime(), default=now, nullable=False)
    job=relationship("Job", back_populates="events")
