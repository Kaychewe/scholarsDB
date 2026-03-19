# scholarsDB

## High-Level Concept

A Django-based web application that helps graduate students discover, track, and apply for scholarships by intelligently aggregating funding opportunities from multiple sources and tailoring them to each student’s academic profile.

At its heart is a dynamic fetching engine that continuously discovers, normalizes, and updates scholarship opportunities from universities, foundations, government portals, and professional societies.

## Core User Problem (What We’re Solving)

Graduate students struggle with:

- Fragmented scholarship information across hundreds of websites
- Poor search tools (PDFs, static pages, outdated lists)
- Missed deadlines
- Scholarships that technically exist but don’t surface for their field

This app turns scholarship discovery into a personalized, searchable, continuously updated system.

## Core Features (User-Facing)

### 1. Profile-Driven Discovery

Each student creates a structured profile:

- Field / discipline (e.g., Bioinformatics, Mechanical Engineering)
- Major / department
- Degree level (MS, PhD, MD/PhD)
- Citizenship / residency
- Institution (optional but powerful)
- Keywords / research interests

These attributes drive relevance scoring in the backend.

### 2. Smart Scholarship Search & Filters

Students can search scholarships using:

- Field / discipline
- Degree level
- Eligibility (citizenship, demographics, institution)
- Funding type (fellowship, travel grant, tuition support)
- Deadline window
- Award amount
- Application complexity (essay-only vs. full proposal)

Results feel Google-like, not a static list.

### 3. Application Tracking

For each scholarship:

- Save / bookmark
- Mark status: Interested → Applying → Submitted → Awarded
- Upload documents (CV, statements)
- Deadline reminders (email / dashboard alerts)

## The Core: Dynamic Fetching Engine

This is what makes the app powerful and defensible.

### Design Philosophy

The fetching engine is:

- Modular (each source is independent)
- Extensible (new sources added without refactoring)
- Resilient (handles broken pages, format changes)
- Continuously updating

Think of it as ETL for scholarships.

## Fetching Engine Architecture

### 1. Source Registry

A database table defines where to fetch from.

Each source entry includes:

- Source name (e.g., “NSF”, “NIH”, “University Fellowships”)
- Source type:
  - HTML webpage
  - RSS feed
  - API
  - PDF directory
- Fetch frequency (daily / weekly / monthly)
- Parsing strategy
- Trust level / priority

This allows the engine to scale from 10 to 1,000 sources.

### 2. Fetch Workers (Celery + Redis)

Each source is handled by a fetch worker:

- Scheduled via Celery Beat
- Fetches raw content
- Stores raw HTML / JSON / PDF snapshots
- Logs changes over time

This separation means:

- Fetching ≠ parsing ≠ indexing
- Failures don’t break the system

### 3. Intelligent Parsing Layer

Each source has a parser class that extracts:

- Scholarship title
- Deadline(s)
- Eligibility text
- Funding amount
- Application URL
- Field relevance keywords

Parsers can be:

- Rule-based (XPath / CSS selectors)
- Regex-based (for messy sites)
- ML-assisted (NER for eligibility text)

All output is normalized into a single schema.

### 4. Normalization & Deduplication

The engine:

- Normalizes date formats, currencies, degree names
- Detects duplicates across sources (e.g., same NSF fellowship listed on multiple sites)
- Maintains version history (deadlines change!)

Each scholarship has:

- Canonical record
- Source provenance
- Update timestamps

### 5. Relevance Scoring Engine

When a student searches:

Scholarships are scored against their profile using:

- Field match
- Degree match
- Eligibility confidence
- Keyword similarity
- Deadline proximity

This creates ranked results, not flat lists.

(Down the road, this becomes ML-powered.)

## Implementation Milestones

### Milestone 0 - Working MVP (now)

- Django app + scholarship catalog UI
- Source registry (JSON URL + local JSON file)
- Manual fetch via UI or management command
- Normalization into a single schema

### Milestone 1 - Scheduled Fetching

- Celery + Redis workers
- Per-source schedules and retries
- Snapshot retention + failure alerts

### Milestone 2 - Parsing & Dedup Engine

- Source-specific parser classes
- Duplicate detection across sources
- Version history per scholarship

### Milestone 3 - Relevance Scoring

- Profile-based ranking
- Keyword similarity and deadline boosts
- Early ML experiments

## Quick start

```bash
python -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
python manage.py migrate
python manage.py runserver
```

Open `http://127.0.0.1:8000/` and use the form to fetch scholarships.

You can also seed a default local source and fetch via CLI:

```bash
python manage.py fetch_scholarships --seed-default-source
```

## Live Sources (RSS/API)

We keep a curated list of real scholarship feeds in `scholarships/data/sources.json`.

Load or refresh them into the DB:

```bash
python manage.py load_sources
python manage.py fetch_scholarships
```

Note: some sources are RSS feeds from scholarship aggregators. Always review their terms of use before scaling up fetching.

## Public API Fetchers (early batch)

Use the fetcher scripts for NIH RePORTER, USAspending, and OpenAlex:

```bash
python manage.py fetch_public_apis --limit 25
```

These use a shared `BaseFetcher` and write results into the scholarships table (for inspection/testing).

## Optional: Custom data source

Set `SCHOLARSHIP_SOURCE_URL` in `scholarsdb/settings.py` (or via environment variable) to point at a JSON endpoint returning a list of scholarships with the same fields as `scholarships/data/scholarships.json`.
# scholarsDB
