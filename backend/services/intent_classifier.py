from typing import Dict, Any

class IntentClassifier:
    """
    Classifies citizen intent: Rights Analysis vs RTI Drafting.
    """
    @classmethod
    def classify(cls, query: str) -> Dict[str, Any]:
        lower = query.lower()
        
        # Check if citizen explicitly wants government files, expenditure, RTI records
        rti_indicators = ["rti", "how much spent", "tender", "contractor", "vacancies", "records", "budget", "certified copy", "inspection", "sanction order"]
        if any(ind in lower for ind in rti_indicators):
            return {
                "intent": "RTI_DRAFTING",
                "confidence": 0.92,
                "recommended_action": "RTI Application under Section 6(1)"
            }
        
        return {
            "intent": "RIGHTS_NAVIGATOR",
            "confidence": 0.88,
            "recommended_action": "Legal Rights Exploration & Dispute Resolution Timeline"
        }

intent_classifier = IntentClassifier()
