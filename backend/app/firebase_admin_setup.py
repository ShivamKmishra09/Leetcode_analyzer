# app/firebase_admin_setup.py
import firebase_admin
from firebase_admin import credentials, firestore, auth
from .config import config

def initialize_firebase():
    """
    Initializes the Firebase Admin SDK.
    """
    if not firebase_admin._apps:
        if config.SERVER.MODE == "DEV":
            cred = credentials.Certificate(config.FIREBASE_CREDENTIALS_PATH)
            firebase_admin.initialize_app(cred)
        else:
            # In production, Firebase Admin SDK automatically finds credentials
            # if GOOGLE_APPLICATION_CREDENTIALS is set.
            firebase_admin.initialize_app()

    return auth, firestore.client()

auth_client, firestore_client = initialize_firebase()