# Workflow Mapping

## Current workflow
```mermaid
flowchart TD
 A[Customer asks question] --> B[Agent reads message]
 B --> C[Agent searches policy files or order sheet]
 C --> D[Agent interprets information]
 D --> E[Agent writes response or ticket]
 E --> F[Human review and send]
```

## Proposed workflow
```mermaid
flowchart TD
 A[Support agent enters request] --> B{Request type}
 B -->|Policy| C[Search policy documents]
 C --> D[Show answer and source citation]
 B -->|Order| E[Read-only order lookup]
 E --> F[Display matching synthetic record]
 B -->|Ticket| G[Create ticket draft]
 G --> H[Human reviews draft]
 H --> I{Explicit approval?}
 I -->|No| J[Keep as draft]
 I -->|Yes| K[Mark approved in session only]
```

The prototype does not send messages or modify retailer systems.
