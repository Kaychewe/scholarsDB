from typing import Any, Dict, Iterable

from .base import BaseFetcher


class NihReporterFetcher(BaseFetcher):
    key = "nih_reporter"
    name = "NIH RePORTER"
    provider = "NIH"
    api_url = "https://api.reporter.nih.gov/v2/projects/search"

    def fetch_raw(self, limit: int) -> Iterable[Dict[str, Any]]:
        payload = {
            "criteria": {"include_active_projects": True},
            "offset": 0,
            "limit": limit,
        }
        data = self.post_json(self.api_url, payload)
        return data.get("results", [])

    def normalize_entry(self, entry: Dict[str, Any]) -> Dict[str, Any]:
        project_id = entry.get("project_id") or entry.get("appl_id")
        external_id = entry.get("project_num") or project_id or ""
        title = entry.get("project_title") or ""
        description = entry.get("abstract_text") or ""
        amount = entry.get("award_amount") or entry.get("fy_total_cost") or ""
        url = entry.get("project_detail_url") or ""

        if project_id and not url:
            url = f"https://reporter.nih.gov/project-details/{project_id}"

        return {
            "external_id": str(external_id),
            "title": title,
            "provider": self.provider,
            "country": "USA",
            "level": "",
            "field_of_study": "",
            "amount": str(amount) if amount is not None else "",
            "deadline": "",
            "url": url,
            "description": description,
        }
