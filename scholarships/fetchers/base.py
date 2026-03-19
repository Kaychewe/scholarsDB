import json
from abc import ABC, abstractmethod
from typing import Any, Dict, Iterable, List

import requests


class BaseFetcher(ABC):
    key = ""
    name = ""
    provider = ""
    source_type = "api"
    default_limit = 50

    def __init__(self, timeout: int = 20) -> None:
        self.timeout = timeout

    @abstractmethod
    def fetch_raw(self, limit: int) -> Iterable[Dict[str, Any]]:
        raise NotImplementedError

    @abstractmethod
    def normalize_entry(self, entry: Dict[str, Any]) -> Dict[str, Any]:
        raise NotImplementedError

    def fetch(self, limit: int | None = None) -> List[Dict[str, Any]]:
        limit = limit or self.default_limit
        return [self.normalize_entry(entry) for entry in self.fetch_raw(limit)]

    def get_json(self, url: str, params: Dict[str, Any] | None = None) -> Dict[str, Any]:
        response = requests.get(url, params=params, timeout=self.timeout)
        response.raise_for_status()
        return response.json()

    def post_json(self, url: str, payload: Dict[str, Any]) -> Dict[str, Any]:
        response = requests.post(url, json=payload, timeout=self.timeout)
        response.raise_for_status()
        return response.json()

    def dumps(self, payload: Any) -> str:
        return json.dumps(payload, ensure_ascii=True, indent=2)
