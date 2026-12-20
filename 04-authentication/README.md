# Authentication Labs

## Labs Completed
- Username enumeration via different responses
- 2FA simple bypass
- Password reset broken logic
- Password reset poisoning via middleware

## Key Lessons
- Error messages, response length, and status codes can leak valid usernames.
- 2FA must be enforced on every authenticated route.
- Password reset tokens must be tied to the username.
- Never trust `X-Forwarded-Host` for building reset links.
- Always use generic login errors and rate limiting.
