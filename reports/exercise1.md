# Bug reports for exercise1.py

Line: 3
Problem: The condition `n % 2 == 1` checks if a number is odd, not even. According to the docstring "true for even numbers", it should return `True` when `n` is even, which means `n % 2 == 0`. The current implementation is incorrect.
Example: is_even(4) should return True (since 4 is even), but currently returns False.
Fix: return n % 2 == 0

Line: 8
Problem: The function `rectangle_area` incorrectly returns the sum of width and height instead of the product. The docstring "area of a rectangle" implies the area should be width × height, not width + height.
Example: rectangle_area(5, 3) should return 15, but currently returns 8.
Fix: return width * height

Line: 13
Problem: The function `double(n)` adds 2 to n, but the docstring "twice the number n" means it should return 2×n. The current implementation is incorrect.
Example: double(5) should return 10, but currently returns 7.
Fix: return n * 2
