from typing import Any, Dict, Iterable

from .base import BaseFetcher


class UsaSpendingFetcher(BaseFetcher):
    key = "usaspending_awards"
    name = "USAspending Awards"
    provider = "USAspending.gov"
    api_url = "https://api.usaspending.gov/api/v2/awards/"

    def fetch_raw(self, limit: int) -> Iterable[Dict[str, Any]]:
        payload = {
            "filters": {},
            "fields": [
                "Award ID",
                "Recipient Name",
                "Description",
                "Award Amount",
                "Action Date",
                "Recipient Location Country Name",
                "Awarding Agency",
            ],
            "page": 1,
            "limit": limit,
        }
        data = self.post_json(self.api_url, payload)
        return data.get("results", [])

    def normalize_entry(self, entry: Dict[str, Any]) -> Dict[str, Any]:
        external_id = entry.get("Award ID", "")
        provider = entry.get("Awarding Agency", "") or self.provider
        description = entry.get("Description") or ""
        amount = entry.get("Award Amount") or ""
        country = entry.get("Recipient Location Country Name") or ""
        title = entry.get("Recipient Name") or "Federal Award"
        action_date = entry.get("Action Date") or ""

        return {
            "external_id": str(external_id),
            "title": title,
            "provider": provider,
            "country": country,
            "level": "",
            "field_of_study": "",
            "amount": str(amount) if amount is not None else "",
            "deadline": "",
            "url": "",
            "description": description or f"USAspending award action date: {action_date}",
        }
