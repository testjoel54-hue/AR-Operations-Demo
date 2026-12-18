# AR Operations public demo
Fictional data only. This is a FastAPI-hosted interactive browser demo, not a production healthcare application. No authentication, database or persistent storage. Reload resets changes.

## Publish on Render
1. Extract ZIP. Create a GitHub repository and upload the files at its root.
2. In Render dashboard choose New > Web Service and connect the repository (or use Blueprint with render.yaml).
3. Select Python runtime. Build: `pip install -r requirements.txt`. Start: `uvicorn main:app --host 0.0.0.0 --port $PORT`.
4. Select an available instance plan, deploy, and open the HTTPS URL Render assigns. Health endpoint: /api/health.
5. Test claims, payments, follow-ups, CSV, reset and mobile layout. Never enter real patient data.
