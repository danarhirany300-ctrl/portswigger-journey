# OS Command Injection Labs

## Labs Completed
- OS command injection, simple case
- Blind OS command injection with time delays
- Blind OS command injection with output redirection

## Key Lessons
- Never pass user input directly into a shell command.
- `;`, `|`, `||`, `&`, `&&`, `$()` can all be command separators.
- Simple case: inject `;whoami` into `storeId` and read output directly.
- Blind time-based: use `||ping -c 10 127.0.0.1||` to cause a 10-second delay.
- Blind output redirection: write command output to a web-accessible file with `> /var/www/images/result.txt`, then fetch it.
- Fix: use safe APIs like `subprocess.run([...], shell=False)` and strict input validation.

## Tools Used
- Burp Suite Repeater
- Time-based response measurement
- Web-accessible file redirection
