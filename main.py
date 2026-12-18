from fastapi import FastAPI
from fastapi.responses import FileResponse
from pathlib import Path
app = FastAPI(title='AR Operations Demo')
@app.get('/')
def home():
    return FileResponse(Path(__file__).with_name('index.html'))
@app.get('/api/health')
def health():
    return {'status':'ok','mode':'fictional-demo'}
