# Production deployment

Use for: Release, CDN and operations.

## Technique selection and verification

### Asset delivery
- Implementation: Use content-hashed assets and correct MIME/CORS for models, WASM and textures.
- Acceptance: Test production URLs and cache headers.

### Caching
- Implementation: Cache immutable hashed assets long-term; avoid stale HTML/service worker issues.
- Acceptance: Test upgrade and rollback.

### Streaming
- Implementation: Set byte budgets and prioritize hero; handle partial network failures.
- Acceptance: Test throttled and offline states.

### Security
- Implementation: Validate asset URLs, avoid arbitrary script execution, restrict CSP consistently, no secrets in client.
- Acceptance: Review dependency and upload risks.

### CI/CD
- Implementation: Run builds, tests and smoke checks in CI; keep deployment separate and authorized.
- Acceptance: Verify job logs and release commit.

### Monitoring/rollback
- Implementation: Track errors, web vitals and version; retain prior artifact and migration notes.
- Acceptance: Test rollback plan without production writes.

## Delivery gate
- Select only techniques relevant to the brief and installed engine. Verify version-specific APIs before implementation.
- Check the acceptance conditions above for selected techniques. Report measurements or mark them untested.
- If costs or reliability exceed the budget, remove the effect or use a lower-cost alternative before release.
