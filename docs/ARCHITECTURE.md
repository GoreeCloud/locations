# Architecture

Planned modular monolith: native/web clients -> authenticated API -> location ingestion and domain modules -> durable spatial storage and outbox -> permission-scoped projections/events. Isolate protocol adapters; preserve raw sources separately from derived journeys and corrections. Candidate DB PostgreSQL/PostGIS, encrypted local SQLite, native map renderer and independently configured Maps service. Codi is the preferred first-party core language, with a Candidate-triggered migration gate; Rust/Axum/Tokio/SQLx/Clap are proposed temporary fallback subject to qualification. Kotlin/Compose Android, SwiftUI iOS, Qt Quick Linux, qualified desktop and React/TypeScript web as appropriate. No selected engine, build or service is verified.

Independently qualify GC UI, Mesh, Identity, Open Sync, Wardveil, GoreeShield and optional AI. Use scoped identities, API versioning, least privilege and fail-closed configuration. Separate user/admin/tracker/gateway privileges; no blanket administrator access to location history. No hardcoded live endpoints.

Internal document revision: rev.1
External document version: not assigned
Last edited: 2026-12-26T00:01:19+00:00
