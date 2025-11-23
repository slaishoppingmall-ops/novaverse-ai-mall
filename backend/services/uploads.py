import os, time, hmac, hashlib
from urllib.parse import quote, unquote
from pydantic_settings import BaseSettings

class Settings(BaseSettings):
    STORAGE: str = "local"  # "local" or "s3"
    SECRET_KEY: str = "dev-secret-change-me"
    AWS_S3_BUCKET: str | None = None
    AWS_S3_REGION: str | None = None

settings = Settings()

# ------- Local signed URL (dev) -------
def _sign_local(path: str, content_type: str, expires_s: int = 600):
    exp = int(time.time()) + expires_s
    msg = f"{path}|{content_type}|{exp}"
    sig = hmac.new(settings.SECRET_KEY.encode(), msg.encode(), hashlib.sha256).hexdigest()
    token = f"{sig}.{exp}.{quote(path)}.{quote(content_type)}"
    return {
        "url": f"/upload/receive?token={token}",
        "method": "PUT",
        "headers": {"Content-Type": content_type},
        "public_url": f"/uploads/secure/{path}",
    }

def verify_local_token(token: str):
    try:
        sig, exp_str, path_q, ctype_q = token.split(".", 3)
        exp = int(exp_str)
        if exp < int(time.time()):
            return None
        path = unquote(path_q)
        ctype = unquote(ctype_q)
        msg = f"{path}|{ctype}|{exp}"
        sig2 = hmac.new(settings.SECRET_KEY.encode(), msg.encode(), hashlib.sha256).hexdigest()
        if not hmac.compare_digest(sig, sig2):
            return None
        return {"path": path, "content_type": ctype}
    except Exception:
        return None

# ------- S3 presigned (prod) -------
def sign_s3_put(filename: str, content_type: str):
    import boto3
    if not (settings.AWS_S3_BUCKET and settings.AWS_S3_REGION):
        raise RuntimeError("Missing S3 config")
    s3 = boto3.client("s3", region_name=settings.AWS_S3_REGION)
    key = f"uploads/{filename}"
    url = s3.generate_presigned_url(
        ClientMethod="put_object",
        Params={"Bucket": settings.AWS_S3_BUCKET, "Key": key, "ContentType": content_type},
        ExpiresIn=600,
        HttpMethod="PUT",
    )
    public = f"https://{settings.AWS_S3_BUCKET}.s3.{settings.AWS_S3_REGION}.amazonaws.com/{key}"
    return {"url": url, "method": "PUT", "headers": {"Content-Type": content_type}, "public_url": public}

def sign_upload(filename: str, content_type: str):
    if settings.STORAGE.lower() == "s3":
        return sign_s3_put(filename, content_type)
    return _sign_local(filename, content_type)
