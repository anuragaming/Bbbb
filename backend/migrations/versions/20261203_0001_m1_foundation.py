"""M1 local foundation tables."""
from alembic import op
import sqlalchemy as sa
revision = "20261203_0001"
down_revision = None
branch_labels = None
depends_on = None

def upgrade():
    op.create_table("workspaces",sa.Column("id",sa.String(36),primary_key=True),sa.Column("display_name",sa.String(120),nullable=False),sa.Column("created_at",sa.DateTime(timezone=True),nullable=False))
    op.execute("INSERT INTO workspaces (id, display_name, created_at) VALUES ('00000000-0000-0000-0000-000000000001', 'Local workspace', CURRENT_TIMESTAMP)")
    op.create_table("projects",sa.Column("id",sa.String(36),primary_key=True),sa.Column("workspace_id",sa.String(36),sa.ForeignKey("workspaces.id",ondelete="CASCADE"),nullable=False),sa.Column("name",sa.String(120),nullable=False),sa.Column("description",sa.Text()),sa.Column("status",sa.String(24),nullable=False),sa.Column("revision",sa.Integer(),nullable=False),sa.Column("created_at",sa.DateTime(timezone=True),nullable=False),sa.Column("updated_at",sa.DateTime(timezone=True),nullable=False))
    op.create_index("ix_projects_workspace_id","projects",["workspace_id"])
    op.create_table("project_settings",sa.Column("project_id",sa.String(36),sa.ForeignKey("projects.id",ondelete="CASCADE"),primary_key=True),sa.Column("version",sa.Integer(),primary_key=True),sa.Column("source_locale",sa.String(35)),sa.Column("target_locales",sa.JSON(),nullable=False),sa.Column("preferences",sa.JSON(),nullable=False))
    op.create_table("artifacts",sa.Column("id",sa.String(36),primary_key=True),sa.Column("project_id",sa.String(36),sa.ForeignKey("projects.id",ondelete="CASCADE"),nullable=False),sa.Column("storage_key",sa.String(80),nullable=False,unique=True),sa.Column("role",sa.String(32),nullable=False),sa.Column("status",sa.String(24),nullable=False),sa.Column("media_type",sa.String(100),nullable=False),sa.Column("size_bytes",sa.Integer(),nullable=False),sa.Column("sha256",sa.String(64),nullable=False),sa.Column("created_at",sa.DateTime(timezone=True),nullable=False))
    op.create_index("ix_artifacts_project_id","artifacts",["project_id"]); op.create_index("ix_artifacts_sha256","artifacts",["sha256"])
    op.create_table("assets",sa.Column("id",sa.String(36),primary_key=True),sa.Column("project_id",sa.String(36),sa.ForeignKey("projects.id",ondelete="CASCADE"),nullable=False),sa.Column("original_artifact_id",sa.String(36),sa.ForeignKey("artifacts.id",ondelete="CASCADE"),nullable=False,unique=True),sa.Column("filename",sa.String(255),nullable=False),sa.Column("import_state",sa.String(24),nullable=False),sa.Column("created_at",sa.DateTime(timezone=True),nullable=False))
    op.create_index("ix_assets_project_id","assets",["project_id"])
    op.create_table("media_metadata",sa.Column("asset_id",sa.String(36),sa.ForeignKey("assets.id",ondelete="CASCADE"),primary_key=True),sa.Column("data_json",sa.JSON(),nullable=False))
    op.create_table("jobs",sa.Column("id",sa.String(36),primary_key=True),sa.Column("project_id",sa.String(36),sa.ForeignKey("projects.id",ondelete="CASCADE"),nullable=False),sa.Column("kind",sa.String(80),nullable=False),sa.Column("stage",sa.String(80),nullable=False),sa.Column("status",sa.String(24),nullable=False),sa.Column("progress",sa.Float(),nullable=False),sa.Column("attempt",sa.Integer(),nullable=False),sa.Column("max_attempts",sa.Integer(),nullable=False),sa.Column("payload",sa.JSON(),nullable=False),sa.Column("error_code",sa.String(80)),sa.Column("error_message",sa.Text()),sa.Column("cancel_requested",sa.Boolean(),nullable=False),sa.Column("created_at",sa.DateTime(timezone=True),nullable=False),sa.Column("updated_at",sa.DateTime(timezone=True),nullable=False),sa.Column("started_at",sa.DateTime(timezone=True)),sa.Column("finished_at",sa.DateTime(timezone=True)))
    op.create_index("ix_jobs_project_id","jobs",["project_id"]); op.create_index("ix_jobs_status","jobs",["status"])
    op.create_table("job_events",sa.Column("id",sa.String(36),primary_key=True),sa.Column("job_id",sa.String(36),sa.ForeignKey("jobs.id",ondelete="CASCADE"),nullable=False),sa.Column("sequence",sa.Integer(),nullable=False),sa.Column("type",sa.String(80),nullable=False),sa.Column("payload",sa.JSON(),nullable=False),sa.Column("created_at",sa.DateTime(timezone=True),nullable=False),sa.UniqueConstraint("job_id","sequence"))
    op.create_index("ix_job_events_job_id","job_events",["job_id"])

def downgrade():
    op.drop_index("ix_job_events_job_id",table_name="job_events"); op.drop_table("job_events"); op.drop_index("ix_jobs_status",table_name="jobs"); op.drop_index("ix_jobs_project_id",table_name="jobs"); op.drop_table("jobs"); op.drop_table("media_metadata"); op.drop_index("ix_assets_project_id",table_name="assets"); op.drop_table("assets"); op.drop_index("ix_artifacts_sha256",table_name="artifacts"); op.drop_index("ix_artifacts_project_id",table_name="artifacts"); op.drop_table("artifacts"); op.drop_table("project_settings"); op.drop_index("ix_projects_workspace_id",table_name="projects"); op.drop_table("projects"); op.drop_table("workspaces")
