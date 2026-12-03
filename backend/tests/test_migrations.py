from pathlib import Path
from alembic import command
from alembic.config import Config
from sqlalchemy import create_engine,inspect

def test_upgrade_to_head(tmp_path,monkeypatch):
    db=tmp_path/'migration.sqlite3'; cfg=Config(str(Path(__file__).parents[1]/'alembic.ini')); cfg.set_main_option('sqlalchemy.url',f'sqlite:///{db}')
    monkeypatch.setenv('ANURADUB_DATABASE_URL',f'sqlite:///{db}')
    from app.config import get_settings
    get_settings.cache_clear()
    command.upgrade(cfg,'head'); tables=set(inspect(create_engine(f'sqlite:///{db}')).get_table_names())
    assert {'workspaces','projects','project_settings','assets','artifacts','media_metadata','jobs','job_events','alembic_version'} <= tables
    get_settings.cache_clear()
