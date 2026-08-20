from pathlib import Path
import json
from fastapi import FastAPI,UploadFile,File,HTTPException
from pypdf import PdfReader
from .schemas import ProcessRequest,ProcessResponse
from .service import MultiAgentService
app=FastAPI(title="Enterprise Multi-Agent AI System",version="2.0.0")
service=MultiAgentService()
@app.get("/health")
def health():return {"status":"ok"}
@app.get("/agents")
def agents():return {"agents":list(service.agents)}
@app.post("/process",response_model=ProcessResponse)
def process(req:ProcessRequest):return service.process(req.input_type,req.content,req.metadata,req.session_id)
@app.post("/process-file",response_model=ProcessResponse)
async def process_file(file:UploadFile=File(...),session_id:str|None=None):
    ext=Path(file.filename or "").suffix.lower()
    if ext==".pdf":
        try:text="\n".join(p.extract_text() or "" for p in PdfReader(file.file).pages)
        except Exception as e:raise HTTPException(400,f"PDF extraction failed: {e}")
        typ="pdf"
    elif ext==".json":
        raw=await file.read()
        try:text=json.dumps(json.loads(raw.decode("utf-8")),indent=2)
        except Exception as e:raise HTTPException(400,f"Invalid JSON: {e}")
        typ="json"
    elif ext in {".txt",".eml"}:
        text=(await file.read()).decode("utf-8",errors="replace");typ="email" if ext==".eml" else "query"
    else:raise HTTPException(400,"Supported: PDF, JSON, TXT, EML")
    return service.process(typ,text,{"filename":file.filename},session_id)
@app.delete("/memory/{session_id}")
def clear_memory(session_id:str):service.memory.clear(session_id);return {"status":"cleared"}
