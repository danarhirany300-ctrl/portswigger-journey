# CSRF Labs

## Labs Completed
- CSRF vulnerability with no defenses
- CSRF where token validation depends on token being present
- CSRF where token validation depends on request method
- CSRF where token is duplicated in cookie

## Key Lessons
- Always require a CSRF token for state-changing requests.
- Missing token must be rejected, not skipped.
- GET requests should never change server state.
- Never store CSRF token in a client-side cookie.
- Use server-side session token and validate it properly.
