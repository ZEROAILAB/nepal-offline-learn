# Offline lesson library and local progress

Nepal Offline Learn validates and searches a bilingual local lesson library and stores learner progress in a local JSON file. The current package does not implement a server, account system, remote sync, or encryption.

```mermaid
flowchart LR
  M[manifest.json] --> V[Schema and ID validation]
  V --> P[Safe relative lesson path]
  P --> H[SHA-256 content check]
  H --> J[Bilingual lesson JSON]
  J --> S[NFC case-folded substring search]
  J --> C[Local progress by lesson ID]
```

Each lesson file is checked against its manifest path and SHA-256 digest. Paths must be relative and may not traverse above the library root. Lesson structure requires bilingual English and Nepali titles, summaries, headings, and bodies; the validator checks schema shape rather than translation quality or factual accuracy.

Search NFC-normalizes and case-folds a query and selected lesson text, then uses substring matching. It is exact substring search, not stemming, transliteration, semantic search, or a Nepali morphological analyzer.

Progress is written to a user-local JSON file using a temporary file and replacement. The privacy statement should be read as “the implementation stores progress locally”; local storage alone does not guarantee encryption or protection from other users/processes with file access. Do not put sensitive learner information in progress records.

## Content author checklist

- Record author/source and reuse license for lesson material.
- Keep English and Nepali meaning aligned; request language review for specialist content.
- Use stable lesson IDs and update hashes whenever lesson bytes change.
- State learner prerequisites, level, and estimate as guidance rather than measured outcomes.
- Avoid treating schema validation as pedagogical review.
