# CSRF Labs

## 1. CSRF vulnerability with no defenses
- **Goal:** Change victim's email via forged request.
- **Bug:** No CSRF token in email change form.
- **Exploit:** Hidden form on exploit server auto-submitted with JS.
- **Why it worked:** Browser sends session cookie automatically.
- **Fix:** Require a CSRF token validated server-side.

## 2. CSRF where token validation depends on token being present
- **Bug:** Server only validates token if present.
- **Exploit:** Removed `csrf` parameter entirely.
- **Fix:** Always reject requests missing a token.

## 3. CSRF where token validation depends on request method
- **Bug:** Token only checked for POST, not GET.
- **Exploit:** Changed request to GET via `<img src=...>`.
- **Fix:** Validate CSRF token on all state-changing requests regardless of method.

## 4. CSRF where token is duplicated in cookie
- **Bug:** Server compares body token with cookie token; cookie can be set via CRLF injection.
- **Exploit:** Used search endpoint to inject `Set-Cookie: csrf=fake`, then submitted form with `csrf=fake`.
- **Fix:** Store CSRF token server-side in session, not in cookie.
