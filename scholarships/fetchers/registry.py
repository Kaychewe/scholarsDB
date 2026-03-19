from .nih_reporter import NihReporterFetcher
from .openalex import OpenAlexFundersFetcher
from .usaspending import UsaSpendingFetcher

FETCHERS = [
    NihReporterFetcher(),
    UsaSpendingFetcher(),
    OpenAlexFundersFetcher(),
]
