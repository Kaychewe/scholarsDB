from .base import BaseFetcher
from .nih_reporter import NihReporterFetcher
from .openalex import OpenAlexFundersFetcher
from .usaspending import UsaSpendingFetcher

__all__ = [
    "BaseFetcher",
    "NihReporterFetcher",
    "OpenAlexFundersFetcher",
    "UsaSpendingFetcher",
]
