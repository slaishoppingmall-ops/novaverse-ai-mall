import os
import requests
from fastapi import APIRouter, Request
from fastapi.responses import RedirectResponse

router = APIRouter(prefix="/api/ae", tags=["AliExpress OAuth"])

AE_APP_KEY = os.getenv("ALI_APP_KEY")
AE_APP_SECRET = os.getenv("ALI_APP_SECRET")
AE_REDIRECT_URI = os.getenv("ALI_REDIRECT_URI")
AE_BASE_URL = os.getenv("ALI_API_BASE", "https://api-sg.aliexpress.com/sync")

@router.get("/oauth/start")
def start_auth():
    """
    Redirect the user to AliExpress authorization page.
    """
    auth_url = (
        f"https://api-sg.aliexpress.com/oauth/authorize"
        f"?response_type=code"
        f"&client_id={AE_APP_KEY}"
        f"&redirect_uri={AE_REDIRECT_URI}"
        f"&state=xyz"
    )
    return RedirectResponse(auth_url)

@router.get("/oauth/callback")
def auth_callback(request: Request):
    """
    Handle AliExpress redirect with ?code=...
    Exchange it for an access_token.
    """
    code = request.query_params.get("code")
    if not code:
        return {"error": "Missing code"}

    token_url = f"{AE_BASE_URL}/token"
    payload = {
        "grant_type": "authorization_code",
        "client_id": AE_APP_KEY,
        "client_secret": AE_APP_SECRET,
        "redirect_uri": AE_REDIRECT_URI,
        "code": code,
    }
    res = requests.post(token_url, data=payload)
    data = res.json()

    # Save to file or DB for now
    with open("ae_token.json", "w", encoding="utf-8") as f:
        f.write(res.text)

    return {"msg": "OAuth success", "data": data}
