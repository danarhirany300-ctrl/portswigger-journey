# JWT Attacks Labs

## Labs Completed
- JWT authentication bypass via unverified signature
- JWT authentication bypass via flawed signature verification (`alg: none`)
- JWT authentication bypass via weak signing key

## Key Lessons
- Always verify the JWT signature before trusting any claim.
- Never allow `alg: none` in production.
- Weak HMAC secrets can be cracked offline with wordlists.
- Forged tokens with `sub: administrator` can bypass access control.
- State-changing actions should use POST/DELETE, not GET.

## Tools Used
- Burp Suite Repeater
- jwt.io
- Custom Python HMAC cracker
- jwt.secrets.list wordlist
