# Access Control Labs

## Labs Completed
- Unprotected admin functionality
- Unprotected admin functionality with unpredictable URL
- User role controlled by request parameter
- User ID controlled by request parameter
- User ID controlled by request parameter with password disclosure
- User ID controlled by request parameter with unpredictable user IDs

## Key Lessons
- `robots.txt` leaks hidden paths.
- Hiding links in JavaScript is not security.
- Never trust client-side cookies like `Admin=true`.
- Always check authorization server-side for every request.
- Unpredictable IDs do not fix IDOR if IDs are leaked elsewhere.
