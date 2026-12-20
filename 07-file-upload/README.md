# File Upload Labs

## Labs Completed
- Remote code execution via web shell upload
- Web shell upload via Content-Type restriction bypass
- Web shell upload via path traversal

## Key Lessons
- Validate file content, not just extensions.
- Client-supplied Content-Type can be spoofed.
- Double extensions like `.php.jpg` may still execute.
- Path traversal in filenames can escape upload folders.
- Store uploads outside web root and disable execution.
