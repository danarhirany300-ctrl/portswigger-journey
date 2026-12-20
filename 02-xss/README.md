# XSS Labs

## Labs Completed
- Reflected XSS into HTML context with nothing encoded
- Reflected XSS into HTML context with most tags and attributes blocked
- Reflected XSS into attribute with angle brackets HTML-encoded

## Key Lessons
- Server must encode user input before inserting into HTML.
- Blacklists fail; use allowlists or context-aware encoding.
- `onresize` + iframe can force an event without user interaction.
- `autofocus` + `onfocus` can fire automatically when page loads.
