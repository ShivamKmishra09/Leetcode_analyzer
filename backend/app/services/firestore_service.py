# app/services/firestore_service.py
from ..firebase_admin_setup import firestore_client
from ..models import RevisionProblem
from typing import List

class FirestoreService:
    @staticmethod
    def add_revision_problems(user_id: str, new_revisions: List[RevisionProblem]):
        doc_ref = firestore_client.collection("revisions").document(user_id)
        doc = doc_ref.get()
        
        existing_revisions = []
        if doc.exists:
            existing_revisions_data = doc.to_dict().get("revisions", [])
            existing_revisions = [RevisionProblem(**rev) for rev in existing_revisions_data]

        # Create a dictionary of existing problems for quick lookup
        existing_titles = {rev.title for rev in existing_revisions}

        # Add new revisions if not already present
        for rev in new_revisions:
            if rev.title not in existing_titles:
                rev.find_next_revision_date()
                existing_revisions.append(rev)

        doc_ref.set({
            "userId": user_id,
            "revisions": [rev.dict(by_alias=True) for rev in existing_revisions]
        })

    @staticmethod
    def get_revision_problems(user_id: str) -> List[RevisionProblem]:
        doc_ref = firestore_client.collection("revisions").document(user_id)
        doc = doc_ref.get()
        if doc.exists:
            revisions_data = doc.to_dict().get("revisions", [])
            return [RevisionProblem(**rev) for rev in revisions_data]
        return []

    # ... other firestore methods for analysis caching ...