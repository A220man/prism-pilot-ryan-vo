# Changelog

## 1.14.0 — work-in-progress checkpoint

Partial code published for continued development. Known issues: STATUS.md.

## 1.13.0 — work-in-progress checkpoint

Partial code published for continued development. Known issues: STATUS.md.

## 1.12.0 — work-in-progress checkpoint

Partial code published for continued development. Known issues: STATUS.md.

## 1.11.0 — work-in-progress checkpoint

Partial code published for continued development. Known issues: STATUS.md.

## 1.10.0 — work-in-progress checkpoint

Partial code published for continued development. Known issues: STATUS.md.

## 1.9.0 — work-in-progress checkpoint

Partial code published for continued development. Known issues: STATUS.md.

## 1.8.0 — work-in-progress checkpoint

### Fixed
- **stack-validation** — Fixed `import_plan` roundtrip: validation errors are now preserved when exporting and importing a `StackPlan`. The `StackPlan` model now includes an `errors: List[str]` field, and `export_plan`/`import_plan` functions were updated to maintain error state across the roundtrip.

Partial code published for continued development. Known issues: STATUS.md.

## 1.7.0 — work-in-progress checkpoint

Partial code published for continued development. Known issues: STATUS.md.

## 1.6.1 — work-in-progress checkpoint

### Added
- **stack-validation** — Stack Validation & Planning Engine
  - Deterministic offline validation algorithm with tag compatibility checking
  - Agent-owned selection workflow (service layer)
  - Plan export/import functionality
  - API endpoint `POST /api/v1/stack/validate` for validating skill ID stacks
  - Backend tests: 4 passing tests covering success, missing skills, tag conflicts, and mixed compatibility

## 1.6.0 — work-in-progress checkpoint

Partial code published for continued development. Known issues: STATUS.md.

## 1.5.0 — work-in-progress checkpoint

Partial code published for continued development. Known issues: STATUS.md.

## 1.4.0 — work-in-progress checkpoint

Partial code published for continued development. Known issues: STATUS.md.

## 1.3.0 — work-in-progress checkpoint

### Added
- **catalog-ui** — Catalog Discovery Dashboard
  - React dashboard with skill list, search, category/subcategory filtering, and pagination
  - SkillCard component displaying skill details (name, category, subcategory, description, tags, version, author)
  - SkillList component with search input, category/subcategory dropdowns, pagination controls
  - **SkillDetailModal component for viewing full skill details on click**
  - Typed API client (`catalogApi`) matching backend routes
  - Loading, error (with retry), and empty states
  - Comprehensive frontend tests: 9 SkillCard tests + 13 SkillList tests + 3 App tests = 25 passing
  - Navigation between Health and Catalog views

## 1.2.0 — work-in-progress checkpoint
## 1.3.0 — work-in-progress checkpoint

### Added
- **catalog-ui** — Catalog Discovery Dashboard
  - React dashboard with skill list, search, category/subcategory filtering, and pagination
  - SkillCard component displaying skill details (name, category, subcategory, description, tags, version, author)
  - SkillList component with search input, category/subcategory dropdowns, pagination controls
  - Typed API client (`catalogApi`) matching backend routes
  - Loading, error (with retry), and empty states
  - Comprehensive frontend tests: 9 SkillCard tests + 12 SkillList tests + 3 App tests = 24 passing
  - Navigation between Health and Catalog views

## 1.2.0 — work-in-progress checkpoint

Partial code published for continued development. Known issues: STATUS.md.

## 1.1.0 — work-in-progress checkpoint

Partial code published for continued development. Known issues: STATUS.md.

## 1.0.0 — work-in-progress checkpoint

Partial code published for continued development. Known issues: STATUS.md.

All notable changes to this project will be documented in this file.

## [1.0.0] - 2026-10-21

### Added
- Initial FastAPI/React skeleton (Round 1)
- Health check endpoint `/healthz`
- Dockerfiles for backend and frontend
- docker-compose.yml with Keycloak and persistent volumes
- Feature plan and project structure

## [1.1.0] - 2026-11-05

### Added
- Agentic Skills Catalog API (catalog-api)
  - SQLite-backed catalog with Skill model (name, display_name, description, category, subcategory, tags, version, author, source_url, license)
  - REST endpoints: list (paginated, filterable), get by ID, get by name, create, update, delete, import (bulk)
  - Category and subcategory listing endpoints
  - 15 comprehensive backend tests covering CRUD, pagination, filtering, search, import, and deduplication
- TypeScript types and API client for catalog (frontend)
- SkillCard and SkillList React components with search, filtering, and pagination
- Navigation between Health and Catalog views in frontend
