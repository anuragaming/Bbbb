# ADR-001: Isolate AnuraDub from CloudDrive

- Status: Accepted
- Date: 2026-12-03

## Context

The existing Git root is /data/user/0/ai.antigem/files/home/projects and contains staged CloudDrive work. The requested AnuraDub root is /data/user/0/ai.antigem/files/home/AnuraDub. There is no existing target directory and no CloudDrive folder that can be moved without altering user files.

## Decision

Create AnuraDub as a sibling of the existing Git root under the home directory. All M0 documentation, future project dependencies, venv, database and media storage live under AnuraDub or explicitly configured user data paths. Do not initialize Git or alter CloudDrive's index during M0.

## Alternatives considered

- Add AnuraDub under the existing Git root: rejected because it violates strict isolation.
- Move/rename the existing root into a CloudDrive directory: rejected because it changes user work and Git path.
- Create a new shared workspace and relocate files: rejected because it requires moving existing files.

## Consequences and migration

The physical layout is home/projects plus home/AnuraDub rather than the illustrative workspace/CloudDrive and workspace/AnuraDub layout. This preserves identity and staging. If a future independent Git repository is requested, initialize it only within AnuraDub after path and contents review. No migration of CloudDrive is planned.
