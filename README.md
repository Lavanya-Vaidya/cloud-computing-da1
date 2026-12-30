# Cloud Task Tracker (DA1 - Question 1)

A small Flask task application with automated testing and deployment.

## Run locally (macOS)

```bash
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
python app.py
```

Open http://127.0.0.1:5000

## Run tests

```bash
pytest -q
```

## CI/CD

The GitHub Actions workflow runs tests on pushes and pull requests to `main`.
After tests pass on a push to `main`, it calls the Render deploy hook.

Before deployment, add a GitHub Actions repository secret named
`RENDER_DEPLOY_HOOK` containing the deploy hook URL from the Render service.

## Note

This starter version stores tasks in memory. Tasks reset when the server restarts.
This keeps the first implementation small and easy to explain. It is not intended
for permanent task storage.
