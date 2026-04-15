import os
import sys

sys.path.append(os.path.dirname(__file__))

from utils import add_numbers, reverse_text, safe_int

print("Add:", add_numbers(5, 3))
print("Reverse:", reverse_text("Emmanuel"))
print("Safe int:", safe_int("42"))
print("Safe int fail:", safe_int("hello"))