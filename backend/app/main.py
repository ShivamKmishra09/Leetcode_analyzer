# app/main.py
from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from .config import config
from .routers import submissions, revisions, analysis
from .firebase_admin_setup import auth_client

app = FastAPI(title="LeetCode Analyzer API")

# CORS Middleware
app.add_middleware(
    CORSMiddleware,
    allow_origins=config.SERVER.ALLOWED_ORIGINS,
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Include routers
app.include_router(submissions.router, prefix="/api", tags=["Submissions"])
app.include_router(revisions.router, prefix="/api", tags=["Revisions"])
app.include_router(analysis.router, prefix="/api", tags=["Analysis"])


@app.get("/")
def read_root():
    return {"message": "Welcome to the LeetCode Analyzer API"}

@app.post("/register")
async def register_user(request: dict):
    """
    Verifies the Firebase ID token sent from the client.
    This confirms the user is authenticated with Firebase before we
    proceed with any backend operations.
    """
    id_token = request.get("idToken")
    if not id_token:
        raise HTTPException(status_code=400, detail="ID token is required")
    try:
        # Verify the token against the Firebase Auth service
        # decoded_token = auth_client.verify_id_token(id_token)
        decoded_token = auth_client.verify_id_token(id_token, clock_skew_seconds=5)
        
        # You could add logic here to create a user profile in your own database
        # using the decoded_token['uid']
        return {
            "message": "Authentication successful",
            "user": {
                "uid": decoded_token.get("uid"),
                "email": decoded_token.get("email"),
                "name": decoded_token.get("name"),
                "picture": decoded_token.get("picture"),
            }
        }
    except Exception as e:
        raise HTTPException(status_code=401, detail=f"Failed to authenticate: {e}")

