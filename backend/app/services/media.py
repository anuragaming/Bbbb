import hashlib, json, mimetypes, os, shutil, subprocess, tempfile, wave
from pathlib import Path
from fastapi import HTTPException, UploadFile
from ..config import get_settings

ALLOWED={".mp4",".mov",".mkv",".webm",".avi",".wav",".mp3",".flac",".aac"}
MAGIC={".wav":(b"RIFF",b"WAVE"),".flac":(b"fLaC",),".mp3":(b"ID3",),".mkv":(b"\x1aE\xdf\xa3",),".webm":(b"\x1aE\xdf\xa3",),".mp4":(b"ftyp",),".mov":(b"ftyp",),".avi":(b"RIFF",),".aac":(b"\xff\xf1",b"\xff\xf9")}
def probe(path: Path, ext: str) -> dict:
    data={"container":ext.lstrip("."),"probe_status":"limited"}
    ffprobe=shutil.which("ffprobe")
    if not ffprobe and ext != ".wav":
        raise HTTPException(503,"FFprobe is required to validate this media format")
    if ffprobe:
        try:
            result=subprocess.run([ffprobe,"-v","error","-show_entries","format=duration,format_name:stream=codec_type,codec_name,width,height,avg_frame_rate,sample_rate,channels","-of","json",str(path)],capture_output=True,text=True,timeout=15,check=True)
            parsed=json.loads(result.stdout); data.update(parsed.get("format",{})); data["streams"]=parsed.get("streams",[]); data["probe_status"]="ffprobe"
        except (subprocess.SubprocessError,ValueError,json.JSONDecodeError): raise HTTPException(415,"FFprobe could not validate this media file")
    elif ext==".wav":
        try:
            with wave.open(str(path),"rb") as f: data.update({"duration_seconds":f.getnframes()/f.getframerate(),"sample_rate":f.getframerate(),"channels":f.getnchannels(),"probe_status":"python_wave"})
        except (wave.Error,EOFError): raise HTTPException(415,"Invalid WAV media")
    return data
async def store_upload(upload: UploadFile):
    cfg=get_settings(); filename=Path((upload.filename or "upload").replace("\\","/")).name
    ext=Path(filename).suffix.lower()
    if ext not in ALLOWED: raise HTTPException(415,"Unsupported media extension")
    root=cfg.storage_root.resolve(); root.mkdir(parents=True,exist_ok=True)
    key=__import__("uuid").uuid4().hex; target=root/key; tmp=root/(key+".partial")
    limit=cfg.max_upload_bytes; size=0; digest=hashlib.sha256(); head=b""
    try:
        with tmp.open("xb") as out:
            while chunk:=await upload.read(1024*1024):
                size+=len(chunk)
                if size>limit: raise HTTPException(413,"Media file exceeds configured size limit")
                if len(head)<32: head+=chunk[:32-len(head)]
                digest.update(chunk); out.write(chunk)
            out.flush(); os.fsync(out.fileno())
        signatures=MAGIC.get(ext,())
        if not size or (signatures and not any(sig in head[:16] for sig in signatures)):
            raise HTTPException(415,"File content does not match supported media type")
        os.replace(tmp,target)
        metadata=probe(target,ext)
        return {"filename":filename[:255],"media_type":mimetypes.guess_type(filename)[0] or "application/octet-stream","size_bytes":size,"sha256":digest.hexdigest(),"storage_key":key,"metadata_json":metadata}
    except Exception:
        tmp.unlink(missing_ok=True); target.unlink(missing_ok=True); raise
    finally: await upload.close()
def delete_stored(key:str):
    root=get_settings().storage_root.resolve(); path=(root/key).resolve()
    if root not in path.parents: raise ValueError("Invalid storage key")
    path.unlink(missing_ok=True)
def stored_path(key:str)->Path:
    root=get_settings().storage_root.resolve(); path=(root/key).resolve()
    if root not in path.parents: raise ValueError("Invalid storage key")
    return path
