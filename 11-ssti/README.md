# Server-Side Template Injection (SSTI) Labs

## Labs Completed
- Basic server-side template injection (ERB / Ruby)
- Basic server-side template injection (code context) (Tornado / Python)

## Key Lessons
- SSTI happens when user input is treated as template code, not just text.
- Different engines use different syntax:
  - ERB (Ruby): `<%= 7*7 %>`
  - Tornado/Django/Jinja2 (Python): `{{ 7*7 }}`
  - FreeMarker (Java): `${7*7}`
- A simple test: inject `{{7*7}}` or `<%= 7*7 %>` and see if the page returns `49`.
- Break out of template context using closing braces: `}}` then inject code.
- In Tornado, import `os` and use `os.system()` to run OS commands.
- In ERB, use `system()` to run OS commands.
- Achieved RCE by deleting `/home/carlos/morale.txt`.

## Tools Used
- Burp Suite Repeater
- Browser URL manipulation
- Python / Ruby knowledge
