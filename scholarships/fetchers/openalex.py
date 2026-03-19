from typing import Any, Dict, Iterable

from .base import BaseFetcher


class OpenAlexFundersFetcher(BaseFetcher):
    key = "openalex_funders"
    name = "OpenAlex Funders"
    provider = "OpenAlex"
    api_url = "https://api.openalex.org/funders"

    def fetch_raw(self, limit: int) -> Iterable[Dict[str, Any]]:
        params = {"per-page": limit}
        data = self.get_json(self.api_url, params=params)
        return data.get("results", [])

    def normalize_entry(self, entry: Dict[str, Any]) -> Dict[str, Any]:
        external_id = entry.get("id") or ""
        title = entry.get("display_name") or ""
        country = entry.get("country_code") or ""
        url = entry.get("homepage_url") or ""
        description = entry.get("description") or ""

        return {
            "external_id": str(external_id),
            "title": title,
            "provider": self.provider,
            "country": country,
            "level": "",
            "field_of_study": "",
            "amount": "",
            "deadline": "",
            "url": url,
            "description": description or "OpenAlex funder profile.",
        }
