# flask-cicd-demo

Beginner CI/CD project: Flask app -> GitHub Actions -> Docker image in GHCR -> run on AWS EC2.

- `app/` Flask app (`/` and `/health`)
- `tests/` unit tests
- `Dockerfile` multi-stage: `test` (lint + tests) and `final` (image that is deployed)
- `.github/workflows/ci-cd.yml` the pipeline: test -> build -> deploy
# flask-cicd-demo
