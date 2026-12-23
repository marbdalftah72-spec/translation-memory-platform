# API Documentation Guide

This guide defines how the public API surface of this translation-memory
platform should be documented. It complements `docs/api.md`; it does not
replace it, and it does not claim endpoints that are not implemented.

## Principles

1. **Contract first.** Keep one machine-readable contract (OpenAPI 3.1 for
   HTTP surfaces) in the repository next to the code, and update it in the
   same change as the implementation.
2. **Examples before prose.** Every operation shows one runnable request and
   the real response produced by the current code. Never publish an example
   that was not executed.
3. **Errors are part of the API.** Document every status code the code can
   return, with a stable machine-readable `code`, a human-readable
   `message`, and the offending `param` when applicable.
4. **Version explicitly.** Breaking changes get a new major version and a
   migration note with before/after examples. Additive changes are noted in
   the changelog.
5. **No secrets in examples.** Use placeholders such as `YOUR_API_KEY` and
   keep real credentials in environment variables only.

## Error shape

```json
{
  "error": {
    "code": "validation_error",
    "message": "A required field is missing or invalid.",
    "param": "source_text"
  }
}
```

| Status | Meaning | Documented when |
| --- | --- | --- |
| 200 | Success | Always |
| 400 | Malformed request | Input parsing can fail |
| 401 | Missing or invalid credentials | Auth is required |
| 403 | Authenticated but not allowed | Permissions exist |
| 404 | Resource not found | Lookup by id/name |
| 409 | Conflict with current state | Writes can collide |
| 422 | Semantically invalid input | Validation rules exist |
| 500 | Unexpected server error | Always, generic body only |

## Operation template

Copy this block for each implemented operation and fill it from verified
behaviour only:

```markdown
### `METHOD /path`

One-sentence summary starting with a verb.

**Request**

| Field | Type | Required | Description | Example |
| --- | --- | --- | --- | --- |

**Example request** (executed against the current build)

**Example response** (copied from real output, secrets removed)

**Errors**: list every status code this operation can return.
```

## Documentation checklist

- [ ] Summary, description, tags, and stable operation id for every operation
- [ ] Typed request/response schemas with field descriptions and examples
- [ ] Every error response declared, not only the success path
- [ ] Auth scheme named and shown with a placeholder credential
- [ ] Pagination, filtering, and sorting documented where they exist
- [ ] Idempotency behaviour stated for retryable write operations
- [ ] Examples executed in CI or manually verified before release
- [ ] Changelog entry for any contract change

## Scope note

Documented capabilities must match this repository: fuzzy matching, glossary
enforcement, linguistic QA, TMX-like exchange, leverage reporting, CLI and
API access. Add an operation here only after it exists in code and its
example output has been verified.
