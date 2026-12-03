import json, logging, time
class JsonFormatter(logging.Formatter):
    def format(self, record):
        payload = {"timestamp": time.strftime("%Y-%m-%dT%H:%M:%SZ", time.gmtime(record.created)), "level": record.levelname.lower(), "logger": record.name, "message": record.getMessage()}
        if hasattr(record, "request_id"): payload["request_id"] = record.request_id
        return json.dumps(payload, ensure_ascii=False)
def configure_logging(level="INFO"):
    handler = logging.StreamHandler(); handler.setFormatter(JsonFormatter())
    root = logging.getLogger(); root.handlers[:] = [handler]; root.setLevel(level.upper())
