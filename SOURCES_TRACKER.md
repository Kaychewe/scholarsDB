# Scholarship Sources Tracker

This file tracks which source integrations work, which require credentials, and which are blocked.

Status key:
- Working: verified data ingestion
- Partial: reachable but needs parsing/auth
- Pending: not tested yet
- Blocked: access denied or anti-bot

## Strategy

- Prefer RSS or public JSON APIs first.
- Add dedicated fetcher scripts only when a source needs custom auth or parsing.
- Keep sources in `scholarships/data/sources.json` when they can be handled by existing parsers.

## Implemented Parsers

- `rss_v1`: RSS/Atom feed parser in `scholarships/services.py`
- `json_list_v1`: JSON list parser in `scholarships/services.py`

## 1. Dedicated Scholarship / Funding Platforms

| Source | Type | Access | Status | Notes | Parser / Script |
| --- | --- | --- | --- | --- | --- |
| ScholarshipOwl For Business API | API | Partner | Pending | Credentials required | TBD |
| Fastweb Partner API | API | Partner | Pending | Credentials required | TBD |
| Bold.org API | API | Unknown | Pending | Verify public access | TBD |
| Scholarships.com Partner API | API | Partner | Blocked | Cloudflare 403 on public RSS | TBD |
| Chegg Scholarships API | API | Unknown | Pending | Verify public access | TBD |
| Unigo Scholarships API | API | Unknown | Pending | Verify public access | TBD |
| Cappex API | API | Unknown | Pending | Verify public access | TBD |
| Niche Scholarships API | API | Unknown | Pending | Verify public access | TBD |
| Going Merry API | API | Unknown | Pending | Verify public access | TBD |
| Scholly API | API | Unknown | Pending | Verify public access | TBD |
| RaiseMe API | API | Unknown | Pending | Verify public access | TBD |
| Petersons Scholarship API | API | Partner | Pending | Credentials required | TBD |
| College Board Scholarship Search API | API | Partner | Pending | Credentials required | TBD |
| Zinch Scholarship API | API | Legacy | Pending | Likely deprecated | TBD |
| Sallie Mae Scholarship API | API | Unknown | Pending | Verify public access | TBD |
| TUN Scholarship API | API | Unknown | Pending | Verify public access | TBD |
| Appily Scholarship API | API | Unknown | Pending | Verify public access | TBD |
| CareerOneStop Scholarship API | API | Unknown | Pending | Verify public access | TBD |
| Opportunity Desk API | API | Unknown | Partial | RSS feed works | rss_v1 |
| Scholars4Dev API | API | Unknown | Partial | RSS feed works | rss_v1 |
| InternationalScholarships.com API | API | Unknown | Pending | Verify public access | TBD |
| DAAD Funding Database API | API | Unknown | Pending | Verify public access | TBD |
| EURAXESS Funding API | API | Unknown | Pending | Verify public access | TBD |
| FindAPhD API | API | Unknown | Blocked | RSS returned 403 | TBD |
| PhDportal API | API | Unknown | Pending | Verify public access | TBD |
| Mastersportal Funding API | API | Unknown | Pending | Verify public access | TBD |
| PostdocJobs Funding API | API | Unknown | Pending | Verify public access | TBD |

## 2. Government & Public Grants

| Source | Type | Access | Status | Notes | Parser / Script |
| --- | --- | --- | --- | --- | --- |
| Grants.gov API | API | Public | Pending | Confirm endpoints | TBD |
| Grants.gov Search API (v2) | API | Public | Pending | Confirm endpoints | TBD |
| NIH RePORTER API | API | Public | Working | Fetcher returns results (uses `results`). | fetch_public_apis |
| NIH ExPORTER API | API | Public | Pending | Confirm endpoints | TBD |
| NSF Award Search API | API | Public | Pending | Confirm endpoints | TBD |
| NSF Funding Opportunities API | API | Public | Pending | Confirm endpoints | TBD |
| NASA Open Innovation API | API | Public | Pending | Confirm endpoints | TBD |
| NASA NSPIRES API | API | Public | Pending | Confirm endpoints | TBD |
| Dept of Education Open Data API | API | Public | Pending | Confirm endpoints | TBD |
| SAM.gov Opportunities API | API | Public | Pending | Confirm endpoints | TBD |
| USAspending.gov API | API | Public | Blocked | API endpoints return 404 from current environment. | fetch_public_apis |
| Data.gov Education Grants API | API | Public | Pending | Confirm endpoints | TBD |
| HUD Grants API | API | Public | Pending | Confirm endpoints | TBD |
| USDA NIFA Grants API | API | Public | Pending | Confirm endpoints | TBD |
| DOE PAMS API | API | Public | Pending | Confirm endpoints | TBD |
| DoD SBIR/STTR API | API | Public | Pending | Confirm endpoints | TBD |
| ARPA-E Funding API | API | Public | Pending | Confirm endpoints | TBD |
| CDC Funding API | API | Public | Pending | Confirm endpoints | TBD |
| VA Research Grants API | API | Public | Pending | Confirm endpoints | TBD |
| IMLS Grants API | API | Public | Pending | Confirm endpoints | TBD |
| NEH Grants API | API | Public | Pending | Confirm endpoints | TBD |
| NEA Grants API | API | Public | Pending | Confirm endpoints | TBD |
| NOAA Grants API | API | Public | Pending | Confirm endpoints | TBD |
| Fulbright Program API | API | Unknown | Pending | Verify public access | TBD |
| State Dept Exchange Programs API | API | Unknown | Pending | Verify public access | TBD |
| European Commission CORDIS API | API | Public | Pending | Confirm endpoints | TBD |
| Horizon Europe Funding API | API | Unknown | Pending | Verify public access | TBD |
| UKRI API | API | Unknown | Pending | Verify public access | TBD |
| Wellcome Trust Grant Data API | API | Unknown | Pending | Verify public access | TBD |
| CIHR Funding API | API | Unknown | Pending | Verify public access | TBD |
| NSERC Award API | API | Unknown | Pending | Verify public access | TBD |
| SSHRC Funding API | API | Unknown | Pending | Verify public access | TBD |
| Australian Research Council API | API | Unknown | Pending | Verify public access | TBD |
| NHMRC Grants API | API | Unknown | Pending | Verify public access | TBD |
| JSPS API | API | Unknown | Pending | Verify public access | TBD |
| Swiss NSF API | API | Unknown | Pending | Verify public access | TBD |
| German Federal Funding API | API | Unknown | Pending | Verify public access | TBD |
| Research Councils UK Gateway API | API | Unknown | Pending | Verify public access | TBD |
| European Research Council API | API | Unknown | Pending | Verify public access | TBD |

## 3. University & Institutional Feeds

| Source | Type | Access | Status | Notes | Parser / Script |
| --- | --- | --- | --- | --- | --- |
| Open University Funding API | API | Unknown | Pending | Verify public access | TBD |
| University of California Funding API | API | Unknown | Pending | Verify public access | TBD |
| University of Texas System Fellowship API | API | Unknown | Pending | Verify public access | TBD |
| California State University Scholarships API | API | Unknown | Pending | Verify public access | TBD |
| Ivy Plus Fellowship Consortium API | API | Unknown | Pending | Verify public access | TBD |
| Big Ten Academic Alliance Fellowship API | API | Unknown | Pending | Verify public access | TBD |
| Association of American Universities Funding API | API | Unknown | Pending | Verify public access | TBD |
| CampusLogic Scholarship API | API | Partner | Pending | Credentials required | TBD |
| Blackbaud Scholarship Management API | API | Partner | Pending | Credentials required | TBD |
| AcademicWorks Scholarship API | API | Partner | Pending | Credentials required | TBD |
| AwardSpring Scholarship API | API | Partner | Pending | Credentials required | TBD |
| Foundant Grant Lifecycle API | API | Partner | Pending | Credentials required | TBD |
| InfoReady Review API | API | Partner | Pending | Credentials required | TBD |
| Submittable API | API | Partner | Pending | Credentials required | TBD |
| FluidReview API | API | Legacy | Pending | Likely deprecated | TBD |
| Slate Scholarship API | API | Partner | Pending | Credentials required | TBD |

## 4. Foundation & Nonprofit Grants

| Source | Type | Access | Status | Notes | Parser / Script |
| --- | --- | --- | --- | --- | --- |
| Open Philanthropy API | API | Unknown | Pending | Verify public access | TBD |
| Ford Foundation Grants API | API | Unknown | Pending | Verify public access | TBD |
| Gates Foundation Grant Data API | API | Unknown | Pending | Verify public access | TBD |
| Simons Foundation Grant API | API | Unknown | Pending | Verify public access | TBD |
| Sloan Foundation Grant API | API | Unknown | Pending | Verify public access | TBD |
| Kavli Foundation Funding API | API | Unknown | Pending | Verify public access | TBD |
| HHMI Grants API | API | Unknown | Pending | Verify public access | TBD |
| Chan Zuckerberg Initiative API | API | Unknown | Pending | Verify public access | TBD |
| Rockefeller Foundation API | API | Unknown | Pending | Verify public access | TBD |
| Mellon Foundation Grants API | API | Unknown | Pending | Verify public access | TBD |
| Carnegie Corporation API | API | Unknown | Pending | Verify public access | TBD |
| MacArthur Foundation Grants API | API | Unknown | Pending | Verify public access | TBD |
| Pew Charitable Trusts Grants API | API | Unknown | Pending | Verify public access | TBD |
| Doris Duke Charitable Foundation API | API | Unknown | Pending | Verify public access | TBD |
| Moore Foundation Grant API | API | Unknown | Pending | Verify public access | TBD |
| Alfred P. Sloan Fellowship API | API | Unknown | Pending | Verify public access | TBD |
| American Cancer Society Grants API | API | Unknown | Pending | Verify public access | TBD |
| American Heart Association API | API | Unknown | Pending | Verify public access | TBD |
| Alzheimers Association API | API | Unknown | Pending | Verify public access | TBD |
| March of Dimes Grants API | API | Unknown | Pending | Verify public access | TBD |

## 5. Discipline-Specific Funding

| Source | Type | Access | Status | Notes | Parser / Script |
| --- | --- | --- | --- | --- | --- |
| IEEE Funding API | API | Unknown | Pending | Verify public access | TBD |
| ACM Research Funding API | API | Unknown | Pending | Verify public access | TBD |
| ACS Grants API | API | Unknown | Pending | Verify public access | TBD |
| APS Grants API | API | Unknown | Pending | Verify public access | TBD |
| American Mathematical Society API | API | Unknown | Pending | Verify public access | TBD |
| Society for Neuroscience Grants API | API | Unknown | Pending | Verify public access | TBD |
| American Society for Microbiology API | API | Unknown | Pending | Verify public access | TBD |
| American Society of Human Genetics API | API | Unknown | Pending | Verify public access | TBD |
| American Statistical Association API | API | Unknown | Pending | Verify public access | TBD |
| American Educational Research Association API | API | Unknown | Pending | Verify public access | TBD |
| Ecological Society of America API | API | Unknown | Pending | Verify public access | TBD |
| Geological Society of America API | API | Unknown | Pending | Verify public access | TBD |
| Royal Society Grants API | API | Unknown | Pending | Verify public access | TBD |
| British Academy Funding API | API | Unknown | Pending | Verify public access | TBD |
| EMBO API | API | Unknown | Pending | Verify public access | TBD |
| Cold Spring Harbor Fellowship API | API | Unknown | Pending | Verify public access | TBD |
| Human Frontier Science Program API | API | Unknown | Pending | Verify public access | TBD |

## 6. Aggregators & Meta-APIs

| Source | Type | Access | Status | Notes | Parser / Script |
| --- | --- | --- | --- | --- | --- |
| Apify Grants Scraper API | API | Paid | Pending | Requires account | TBD |
| SerpApi Google Scholarships | API | Paid | Pending | Requires account | TBD |
| SerpApi Google Grants | API | Paid | Pending | Requires account | TBD |
| Bing Web Search API | API | Paid | Pending | Requires account | TBD |
| Google Custom Search API | API | Paid | Pending | Requires account | TBD |
| Common Crawl Index API | API | Public | Pending | Needs crawler logic | TBD |
| OpenAlex API | API | Public | Partial | Funder fetcher works; not scholarships yet. | fetch_public_apis |
| Crossref Funder Registry API | API | Public | Pending | Funder data only | TBD |
| OpenAIRE Funding API | API | Public | Pending | Confirm endpoints | TBD |
| Dimensions Grants API | API | Paid | Pending | Requires account | TBD |
| Lens.org Grant API | API | Paid | Pending | Requires account | TBD |
| Semantic Scholar API | API | Public | Pending | Not focused on funding | TBD |
| CORE API | API | Public | Pending | Research outputs | TBD |

## 7. International & Development Funding

| Source | Type | Access | Status | Notes | Parser / Script |
| --- | --- | --- | --- | --- | --- |
| World Bank Grants API | API | Unknown | Pending | Verify public access | TBD |
| UNDP Funding API | API | Unknown | Pending | Verify public access | TBD |
| UNESCO Fellowships API | API | Unknown | Pending | Verify public access | TBD |
| EBRD API | API | Unknown | Pending | Verify public access | TBD |
| Asian Development Bank Grants API | API | Unknown | Pending | Verify public access | TBD |
| African Development Bank API | API | Unknown | Pending | Verify public access | TBD |
| Global Innovation Fund API | API | Unknown | Pending | Verify public access | TBD |
| Newton Fund API | API | Unknown | Pending | Verify public access | TBD |
| Marie Curie Actions API | API | Unknown | Pending | Verify public access | TBD |
| Commonwealth Scholarships API | API | Unknown | Pending | Verify public access | TBD |
| Erasmus+ Funding API | API | Unknown | Pending | Verify public access | TBD |

## Verified Working Feeds (Current)

These are already usable via `rss_v1` and appear in `scholarships/data/sources.json`:

- Opportunity Desk - Scholarships (RSS)
- Opportunity Desk - Fellowships (RSS)
- Scholars4Dev - Scholarships (RSS)
- Scholars4Dev - Fellowships (RSS)
- Scholarships Office (RSS)

## Next Steps

- Confirm which partners can provide credentials.
- Add API-specific fetchers only when credentials and endpoints are confirmed.
- Expand `sources.json` only with sources that are reachable.
