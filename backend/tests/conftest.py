import os
from pathlib import Path
import pytest
from fastapi.testclient import TestClient
from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker
from sqlalchemy.pool import StaticPool
from app.db import Base, get_db
from app.models import LOCAL_WORKSPACE_ID, Workspace
from app.main import app

@pytest.fixture()
def client(tmp_path,monkeypatch):
    import app.services.media as media
    monkeypatch.setenv("ANURADUB_STORAGE_ROOT",str(tmp_path/"media")); monkeypatch.setenv("ANURADUB_DATABASE_URL","sqlite://")
    from app.config import get_settings
    get_settings.cache_clear()
    engine=create_engine("sqlite://",connect_args={"check_same_thread":False},poolclass=StaticPool)
    Base.metadata.create_all(engine); Session=sessionmaker(bind=engine,expire_on_commit=False)
    with Session() as db: db.add(Workspace(id=LOCAL_WORKSPACE_ID,display_name="Test workspace")); db.commit()
    import app.worker.runner as worker
    monkeypatch.setattr(worker,"SessionLocal",Session)
    def override():
        db=Session()
        try: yield db
        finally: db.close()
    app.dependency_overrides[get_db]=override
    with TestClient(app) as c: yield c
    app.dependency_overrides.clear(); engine.dispose(); get_settings.cache_clear()
