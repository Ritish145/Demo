# Demo: CI/CD practice project

Small Python web app used to practice a CI/CD pipeline (GitHub Actions) and, later, Kubernetes deployment with Helm.

- `app/main.py`: web server with `/` and `/health`, configured by env vars (`GREETING`, `APP_ENV`, `APP_VERSION`, `PORT`)
- `tests/`: unit tests, run by the pipeline's test stage
- `Dockerfile`: container image, runs as a non-root user
- `.github/workflows/ci.yml`: test, then build and push the image to GHCR on pushes to `main`

Run locally:

    python -m unittest discover -s tests -v
    docker build -t demo:test .
    docker run -p 8080:8080 demo:test
