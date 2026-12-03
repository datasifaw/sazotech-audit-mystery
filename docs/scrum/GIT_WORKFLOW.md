
# SAZOTECH AuditMystery - Git Workflow

## Purpose

Maintain a structured Git workflow that provides
traceability between Scrum issues, development branches,
commits, Pull Requests, and project releases.

## Branching Strategy

### main

Stable project version.

The main branch contains initialized project foundations
and validated release-ready changes.

### develop

Integration branch.

Completed features are merged into develop before
a stable version is released.

### feature branches

Dedicated branches associated with Scrum issues.

Naming convention:

    feature/AM-ID-sprintX-description

Examples:

    feature/AM-2-sprint0-branching
    feature/AM-3-sprint0-python-environment
    feature/AM-4-sprint0-ci-pipeline
    feature/AM-5-sprint1-database
    feature/AM-8-sprint2-duplicate-detection
    feature/AM-11-sprint3-streamlit

### fix branches

Dedicated branches for bug corrections.

Example:

    fix/AM-8-sprint2-duplicate-validation

## Commit Convention

Format:

    type(AM-ID): [Sprint X] short description

Supported types:

| Type | Purpose |
|------|---------|
| feat | New feature |
| fix | Bug correction |
| docs | Documentation |
| test | Automated tests |
| refactor | Code restructuring |
| chore | Project maintenance |
| ci | Continuous integration |
| style | Code formatting |
| perf | Performance improvements |

Examples:

    docs(AM-2): [Sprint 0] document Git workflow
    feat(AM-5): [Sprint 1] create SQLite database
    fix(AM-8): [Sprint 2] correct duplicate detection
    ci(AM-4): [Sprint 0] configure GitHub Actions
    test(AM-16): [Sprint 4] add automated tests

## Development Workflow

### Step 1 - Select Scrum Issue

Select an issue from the Product Backlog.

Update its simulated Jira status to In Progress.

### Step 2 - Synchronize develop

    git switch develop
    git pull --ff-only origin develop

### Step 3 - Create Feature Branch

Example:

    git switch -c feature/AM-3-sprint0-python-environment

### Step 4 - Publish Feature Branch

    git push -u origin feature/AM-3-sprint0-python-environment

### Step 5 - Implement Feature

Create or modify the required project files.

Execute relevant tests and validate the results.

### Step 6 - Review Changes

    git status
    git diff
    git diff --stat

### Step 7 - Commit Changes

Use GitHub Desktop or Git commands.

Only stage files associated with the current issue.

Example:

    git add requirements.txt
    git commit -m "chore(AM-3): [Sprint 0] configure dependencies"

### Step 8 - Push Changes

    git push

### Step 9 - Create Pull Request

Source branch:

    feature/AM-ID-sprintX-description

Target branch:

    develop

The Pull Request must include:

- Scrum issue reference.
- Sprint reference.
- Description of changes.
- Testing results.
- Acceptance criteria.
- Known limitations.

### Step 10 - Validate and Merge

Review changes before merging.

Continuous integration must pass when available.

Merge the approved feature into develop.

### Step 11 - Synchronize Local Repository

    git switch develop
    git pull --ff-only origin develop

### Step 12 - Close Scrum Issue

Update the Product Backlog and Sprint documentation.

Mark the issue Done only after its Definition of Done
is satisfied.

## Release Workflow

1. Complete planned Sprint issues.
2. Validate the integration branch.
3. Create a Pull Request from develop into main.
4. Review and merge approved changes.
5. Synchronize main.
6. Create the release tag when appropriate.
7. Publish the release on GitHub.

Target final release:

    v1.0.0

## GitHub Desktop

GitHub Desktop is used to:

- Review local file changes.
- Inspect commit history.
- Create and switch branches.
- Commit changes.
- Push and pull changes.
- Open Pull Requests.

## PowerShell and Git Bash

Both terminals are used for Git operations and
technical verification.

All tools must work on the same local repository.

## Git Safety Rules

- Verify the current branch before modifying files.
- Never commit secrets or credentials.
- Avoid direct feature development on main.
- Avoid force push during normal development.
- Do not merge incomplete features.
- Resolve errors before continuing.
- Keep local and remote branches synchronized.
- Obtain validation before beginning the next issue.

## Jira Simulation Notice

Issue references are maintained manually in the
repository documentation, branch names, commit messages,
and Pull Requests.

No live Jira platform integration is configured.
