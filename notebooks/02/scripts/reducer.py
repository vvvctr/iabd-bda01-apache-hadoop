import sys

# Input arrives sorted by lemma/word (Shuffle & Sort in Hadoop).
# Track the lemma/word currently being accumulated
current_lemma = None
total_count = 0

for line in sys.stdin:
    # Remove trailing whitespace from "stdin"
    line = line.strip()
    if not line:
        continue

    # Split each "lemma<TAB>count" pair
    lemma, count = line.split("\t", 1)
    count = int(count)


    if lemma == current_lemma:
        # If same lemma/word as before: increase current total
        total_count += count
    else:
        # If new lemma/word detected: print total for the previous lemma an reset
        if current_lemma is not None:
            print(f"{current_lemma}\t{total_count}")
        current_lemma = lemma
        total_count = count

# Emit the very last lemma/word after the loop ends (no key change triggers it)
if current_lemma is not None:
    print(f"{current_lemma}\t{total_count}")
