import logging, uuid
from urllib.parse import urlsplit
from fastapi import FastAPI, Request
from fastapi.exceptions import RequestValidationError
from starlette.exceptions import HTTPException as StarletteHTTPException
from fastapi.responses import JSONResponse
from fastapi.middleware.cors import CORSMiddleware
from sqlalchemy import text
from .config import get_settings
from .db import SessionLocal
from .logging_config import configure_logging
from .api.routes import router

cfg=get_settings(); configure_logging(cfg.log_level); log=logging.getLogger("anuradub.api")
app=FastAPI(title="AnuraDub AI",version="1.0.0",docs_url="/api/docs" if cfg.env=="development" else None,redoc_url=None)
app.add_middleware(CORSMiddleware,allow_origins=cfg.origins,allow_credentials=False,allow_methods=["GET","POST","PATCH","DELETE"],allow_headers=["Content-Type","X-Request-ID"])
app.include_router(router)
@app.middleware("http")
async def request_context(request:Request,call_next):
    host=request.headers.get("host","").split(":",1)[0].strip("[]").lower()
    local_hosts={"127.0.0.1","localhost","::1"}
    if host not in local_hosts and not (cfg.env=="development" and host=="testserver"):
        return JSONResponse(status_code=400,content={"status":400,"code":"INVALID_HOST","detail":"Local requests must use a loopback host."},media_type="application/problem+json")
    origin=request.headers.get("origin")
    allowed_origins=set(cfg.origins)|{"http://127.0.0.1:8000","http://localhost:8000"}
    if origin and origin not in allowed_origins:
        return JSONResponse(status_code=403,content={"status":403,"code":"ORIGIN_FORBIDDEN","detail":"Request origin is not allowed."},media_type="application/problem+json")
    if request.url.path.endswith("/assets") and request.method=="POST":
        content_length=request.headers.get("content-length")
        if content_length:
            try: request_bytes=int(content_length)
            except ValueError: return JSONResponse(status_code=400,content={"status":400,"code":"INVALID_CONTENT_LENGTH","detail":"Content-Length must be an integer."},media_type="application/problem+json")
            if request_bytes>cfg.max_upload_bytes+1024*1024:
                return JSONResponse(status_code=413,content={"status":413,"code":"UPLOAD_TOO_LARGE","detail":"Media file exceeds configured size limit."},media_type="application/problem+json")
    request_id=request.headers.get("x-request-id") or str(uuid.uuid4()); response=await call_next(request); response.headers["X-Request-ID"]=request_id
    log.info("http_request",extra={"request_id":request_id})
    return response
@app.exception_handler(Exception)
async def unhandled(request:Request,exc:Exception):
    request_id=request.headers.get("x-request-id",str(uuid.uuid4())); log.exception("unhandled_error",extra={"request_id":request_id}); return JSONResponse(status_code=500,content={"type":"about:blank","title":"Internal Server Error","status":500,"detail":"An unexpected error occurred.","code":"INTERNAL_ERROR","request_id":request_id},media_type="application/problem+json")
@app.exception_handler(StarletteHTTPException)
async def http_error(request:Request,exc:StarletteHTTPException):
    code={404:"NOT_FOUND",409:"CONFLICT",413:"UPLOAD_TOO_LARGE",415:"UNSUPPORTED_MEDIA",422:"VALIDATION_FAILED",503:"SERVICE_UNAVAILABLE"}.get(exc.status_code,"REQUEST_FAILED")
    return JSONResponse(status_code=exc.status_code,content={"type":"about:blank","title":"Request failed","status":exc.status_code,"detail":str(exc.detail),"code":code,"request_id":request.headers.get("x-request-id")},media_type="application/problem+json")
@app.exception_handler(RequestValidationError)
async def validation_error(request:Request,exc:RequestValidationError):
    fields=[{"field":".".join(str(x) for x in e["loc"]),"message":e["msg"]} for e in exc.errors()]
    return JSONResponse(status_code=422,content={"type":"about:blank","title":"Validation failed","status":422,"detail":"One or more fields are invalid.","code":"VALIDATION_FAILED","field_errors":fields,"request_id":request.headers.get("x-request-id")},media_type="application/problem+json")
@app.get("/health",tags=["health"])
def health():
    try:
        with SessionLocal() as db: db.execute(text("SELECT 1"))
        return {"status":"ok","database":"ok"}
    except Exception:
        return JSONResponse(status_code=503,content={"status":"degraded","database":"unavailable"})
