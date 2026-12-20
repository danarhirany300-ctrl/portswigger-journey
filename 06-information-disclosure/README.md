# Information Disclosure Labs

## Labs Completed
- Information disclosure in error messages
- Information disclosure on debug page

## Key Lessons
- Stack traces leak framework versions (Apache Struts 2.3.31).
- Debug pages like `phpinfo.php` expose environment secrets.
- HTML comments can leak hidden paths.
- Never expose debug pages in production.
- Return generic errors to users; log details server-side.
