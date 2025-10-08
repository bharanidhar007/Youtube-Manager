from fastapi import APIRouter, Request
from fastapi.responses import RedirectResponse, JSONResponse
import os

router = APIRouter()

# NOTE: This is a skeleton for the OAuth flow. You must configure GOOGLE_CLIENT_ID, GOOGLE_CLIENT_SECRET,
# and OAUTH_REDIRECT_URI in your environment. For production, store refresh tokens encrypted and secure sessions.
@router.get("/login")
async def login():
    # Redirect user to Google OAuth consent screen (frontend should call this)
    from google_auth_oauthlib.flow import Flow
    client_secrets = os.environ.get('GOOGLE_CLIENT_SECRETS_JSON', None)
    # If using client secrets file, set GOOGLE_CLIENT_SECRETS_JSON to the file path.
    flow = Flow.from_client_config(
        {
            "web": {
                "client_id": os.environ.get('GOOGLE_CLIENT_ID'),
                "client_secret": os.environ.get('GOOGLE_CLIENT_SECRET'),
                "auth_uri": "https://accounts.google.com/o/oauth2/auth",
                "token_uri": "https://oauth2.googleapis.com/token"
            }
        },
        scopes=[
            "openid",
            "email",
            "profile",
            "https://www.googleapis.com/auth/youtube",
            "https://www.googleapis.com/auth/youtube.upload",
            "https://www.googleapis.com/auth/yt-analytics.readonly",
        ],
        redirect_uri=os.environ.get('OAUTH_REDIRECT_URI')
    )
    auth_url, state = flow.authorization_url(access_type='offline', include_granted_scopes='true', prompt='consent')
    return RedirectResponse(auth_url)

@router.get('/callback')
async def callback(request: Request, code: str = None, state: str = None):
    # Exchange code for tokens and get channel info.  Store tokens securely!
    from google_auth_oauthlib.flow import Flow
    flow = Flow.from_client_config(
        {
            "web": {
                "client_id": os.environ.get('GOOGLE_CLIENT_ID'),
                "client_secret": os.environ.get('GOOGLE_CLIENT_SECRET'),
                "auth_uri": "https://accounts.google.com/o/oauth2/auth",
                "token_uri": "https://oauth2.googleapis.com/token"
            }
        },
        scopes=[
            "openid",
            "email",
            "profile",
            "https://www.googleapis.com/auth/youtube",
            "https://www.googleapis.com/auth/youtube.upload",
            "https://www.googleapis.com/auth/yt-analytics.readonly",
        ],
        redirect_uri=os.environ.get('OAUTH_REDIRECT_URI')
    )
    if not code:
        return JSONResponse({"error": "missing code"}, status_code=400)
    flow.fetch_token(code=code)
    credentials = flow.credentials
    # TODO: persist credentials.refresh_token encrypted, plus channel id
    return JSONResponse({"message": "OAuth successful (skeleton)", "scopes": credentials.scopes})
