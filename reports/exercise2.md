Line: 3
Problem: is_passing uses `grade > 5` instead of `grade >= 5`, which fails when `grade` is 5 contrary to "True if the grade is 5 or more".
Example: is_passing(5) returns False, expected True.
Fix: return grade >= 5

Line: 8
Problem: is_valid_password checks `len(password) > 8` instead of `len(password) >= 8`, rejecting 8-character passwords with a digit contrary to "At least 8 characters".
Example: is_valid_password("abcdefg1") returns False, expected True.
Fix: return len(password) >= 8 and any(c.isdigit() for c in password)

Line: 13
Problem: clamp uses `min(x, low)` instead of `min(x, high)`, clamping to `low` instead of `high` contrary to "limited to the range from low to high".
Example: clamp(15, 0, 10) returns 0, expected 10.
Fix: return max(low, min(x, high))
