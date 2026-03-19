# Scholarship System Description

## Purpose

Scholarship discovery is fragmented across hundreds of websites, mailing lists, and PDFs. The goal of scholarsDB is to turn that chaos into a structured, continuously updated system that can be searched, ranked, and acted on by students and administrators.

This document captures how the system is intended to work, so we can reason about scope, quality, and next steps.

## System Overview

The application has three primary layers:

1. Acquisition (fetching engine)
2. Normalization (common schema + dedup)
3. Delivery (search, ranking, tracking)

A telemetry dashboard gives visibility into whether the acquisition layer is healthy and whether we are actually finding useful scholarships.

## Acquisition: Dynamic Fetching Engine

### Sources

Each scholarship source is a record in a source registry. A source defines:

- Name (human label)
- Type (RSS, JSON API, HTML scrape, PDF directory)
- Location (URL or file path)
- Parser (how to interpret the response)
- Fetch cadence and trust level
- Active flag for quick enable/disable

This lets us scale from a handful of sources to hundreds without rewriting code.

### Fetch Workflow

1. Scheduler triggers a fetch job per source.
2. Raw payload is retrieved and stored as a snapshot.
3. Parser extracts entries.
4. Entries are normalized into the common schema.
5. New or changed scholarships are persisted.

Failures should not break the system; they should be visible in telemetry.

## Normalization

Scholarship entries from different sources are normalized into a single schema:

- Title
- Provider
- Country
- Degree level
- Field of study
- Funding amount
- Deadline
- URL
- Description

The system maintains provenance (which source it came from), last seen timestamp, and a stable external identifier per source.

Deduplication becomes important as multiple sources will list the same scholarship. In the MVP we use a per-source identifier; later, we will add cross-source matching.

## Delivery

### Search & Filtering

Users should filter by:

- Degree level
- Field of study
- Eligibility
- Deadline window
- Funding amount

The goal is a Google-like discovery experience, not a static list.

### Relevance Ranking (Future)

Ranking uses a weighted score against a student profile:

- Field match
- Degree match
- Eligibility confidence
- Keyword similarity
- Deadline proximity

This can evolve into ML-based ranking once enough labeled data exists.

### Application Tracking

Users can bookmark scholarships and track progress:

- Interested
- Applying
- Submitted
- Awarded

Optional uploads and reminder notifications come later.

## Telemetry

The telemetry view should answer:

- How many scholarships are indexed?
- How many were discovered in the last week?
- How many sources are active?
- Which sources are failing?
- Which countries/levels/fields are covered?

This is the feedback loop for whether the engine is effective.

## MVP Boundaries

The current MVP prioritizes:

- Live RSS/API sources
- A visible source registry
- A working fetch pipeline
- A basic dashboard and UI

Non-goals for now:

- Large-scale scraping
- High-cost ML ranking
- Complex user workflows

## Next Questions

- Which sources should be prioritized for accuracy and coverage?
- What is the minimum acceptable freshness window?
- What profile fields produce the best ranking signals?
- What level of deduplication is needed early?
