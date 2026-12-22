# Architecture

```mermaid
flowchart LR
 U[Support agent] --> UI[Streamlit user interface]
 UI --> A[Assistant functions]
 A --> P[(Markdown policy files)]
 A --> O[(CSV synthetic orders)]
 UI --> T[Ticket draft and approval gate]
```

## Components
- **Streamlit UI:** three tabs for policy Q&A, order lookup, and ticket drafting.
- **Policy retrieval:** lightweight keyword-overlap matching over Markdown policy files.
- **Order lookup:** exact order ID lookup from a local CSV file; no write path exists.
- **Ticket workflow:** creates a draft in app memory and requires an approval checkbox. No external delivery integration exists.

## Trade-offs
The prototype is simple, transparent, and free to run. Keyword retrieval is not semantic search and may fail on differently worded questions. Production use would require authentication, access controls, audit logging, stronger retrieval evaluation, and approved integrations.
