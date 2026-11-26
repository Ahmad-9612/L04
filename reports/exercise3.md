Line: 3
Problem: average(numbers) divides by len(numbers) without checking for an empty list, causing ZeroDivisionError instead of returning 0 when numbers is empty.
Example: average([]) raises ZeroDivisionError, expected 0.
Fix: if not numbers: return 0; return sum(numbers) / len(numbers)

Line: 8
Problem: first_word(text) indexes text.split()[0] directly without checking if text.split() is empty, causing IndexError on empty or whitespace-only text.
Example: first_word("") raises IndexError, expected "".
Fix: words = text.split(); return words[0] if words else ""

Line: 13
Problem: percent(part, total) divides by total without checking if total == 0, causing ZeroDivisionError instead of returning 0.
Example: percent(5, 0) raises ZeroDivisionError, expected 0.
Fix: if total == 0: return 0; return part / total * 100
