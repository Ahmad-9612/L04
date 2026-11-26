Line: 4
Problem: ADMIN_PASSWORD is hardcoded as a literal string ("admin123") instead of being loaded from the environment.
Example: Hardcoding admin credentials in source code exposes sensitive secrets in the repository.
Fix: Load ADMIN_PASSWORD from os.environ (e.g. os.environ.get("ADMIN_PASSWORD", "")).

Line: 14
Problem: find_user builds a SQL query using string interpolation (f-string) with username, allowing SQL injection.
Example: Passing username = "' OR '1'='1" alters the SQL query structure instead of treating input as a bound parameter.
Fix: Use a parameterized query such as db.execute("SELECT * FROM users WHERE username = ?", (username,)).fetchone().
