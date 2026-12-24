import re
import sys

REGEX = re.compile(r"[a-záéíóúüñ]+")

for line in sys.stdin:
    for word in REGEX.findall(line.lower()):
        print(f"{word}\t1")
