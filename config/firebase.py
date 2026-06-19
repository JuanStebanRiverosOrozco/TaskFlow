import os

import firebase_admin

from firebase_admin import credentials
from firebase_admin import firestore
from firebase_admin import auth

from dotenv import load_dotenv

load_dotenv()

if not firebase_admin._apps:

    cred = credentials.Certificate(
        os.getenv("FIREBASE_CREDENTIALS")
    )

    firebase_admin.initialize_app(cred)

db = firestore.client()


def verify_firebase_token(id_token):
    """
    Verifica un Firebase ID Token.
    """

    return auth.verify_id_token(id_token)