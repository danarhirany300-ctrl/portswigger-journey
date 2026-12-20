# SSRF Labs

## Labs Completed
- Basic SSRF against the local server
- Basic SSRF against another back-end system
- SSRF with blacklist-based input filter

## Key Lessons
- Server-side URL fetching can be abused to reach internal services.
- Blacklists can be bypassed with encodings like `127.1` and `%2561dmin`.
- Use Burp Intruder to scan internal IP ranges.
- Never fetch user-supplied URLs without allowlist and validation.
- Block private IPs and localhost by default.
