# Maintenance

## Monthly review

Update only when something materially changes:

- current projects and project status
- flagship repositories
- contact links
- technical focus
- pinned repository order
- stale or duplicated content

## Workflow model

- `Validate Profile` runs on pushes, pull requests, and manual dispatch.
- `Update Profile Snapshot` runs weekly and manually.
- The update workflow only rewrites `generated/github-stats.svg`.

## Adding a project

1. Verify the repository and current status.
2. Add it to `docs/PROJECT_MATRIX.md`.
3. Update the relevant README section.
4. Add only verified technologies and metrics.
5. Run `python scripts/generate_assets.py` and `python scripts/validate_profile.py`.
