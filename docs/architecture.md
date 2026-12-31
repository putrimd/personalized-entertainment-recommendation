# Planned architecture

    External datasets / APIs
              |
              v
         Data ingestion ---> raw data (local, untracked)
              |
              v
       Validation and preprocessing
              |
              v
       Feature tables / user-item data
              |
              v
       Recommendation models
       popularity | content | collaborative | hybrid
              |
              v
       Top-K ranking and evaluation
              |
              v
          Streamlit demo

## Components
- Ingestion: download MovieLens and retrieve title metadata from approved APIs.
- Storage: keep source files and processed artifacts locally; document schemas and provenance.
- Processing: validate identifiers, missing values, duplicates, and metadata joins.
- Modeling: keep reusable algorithms in src/recommendation/.
- Serving: start with Streamlit. Add Docker or a separate API if deployment needs justify it.

## Security and reproducibility
Keep API keys in .env, never in notebooks or committed files. Record dataset versions and make preprocessing deterministic where possible.
