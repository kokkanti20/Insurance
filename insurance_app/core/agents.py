from typing import List, Dict
from .mongo import get_patients


class InsuranceReportAgent:
    """
    Agent that retrieves a patient's insurance report from MongoDB.
    """

    def __init__(self):
        self.collection = get_patients()

    def search_by_name(self, name: str) -> List[Dict]:
        cursor = self.collection.find(
            {"Name": {"$regex": name, "$options": "i"}},
            {"_id": 0}
        )
        return list(cursor)


class InsuranceChatbotAgent:
    """
    Simple FAQ chatbot for insurance concepts.
    """

    def answer(self, question: str) -> str:
        q = question.lower()

        if "premium" in q or "how much do i pay" in q:
            return (
                "A premium is the monthly or yearly amount you pay to keep "
                "your insurance policy active."
            )

        if "coverage" in q or "benefits" in q:
            return (
                "Coverage refers to the medical services the insurance will pay "
                "for — like hospitalization, medication, or tests."
            )

        if "deductible" in q:
            return (
                "A deductible is the amount you must pay yourself before "
                "insurance starts covering costs."
            )

        if "copay" in q or "co-pay" in q:
            return (
                "A copay is a fixed fee you pay for a service — like $20 for a visit."
            )

        if "claim" in q:
            return (
                "A claim is a request submitted to your insurer asking them to "
                "pay for services you received."
            )

        if "pre-existing" in q:
            return (
                "Pre-existing conditions are health issues you had before taking "
                "insurance. Some plans may limit coverage."
            )

        return (
            "I can help explain basic insurance terms — try asking about premium, "
            "coverage, deductible, claim, copay, or benefits."
        )
