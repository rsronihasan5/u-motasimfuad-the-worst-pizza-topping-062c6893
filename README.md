# The Worst Pizza Topping

Entry for make.fun competition
`u-motasimfuad-the-worst-pizza-topping-062c6893` — one funny line, under
200 characters, pitching a terrible pizza topping.

## Entry (152 characters, one line)

> Try our wet-cement pizza: one scoop, still setting, and your handprint is now a permanent topping — the chef calls it art, the dentist calls it Tuesday.

## Run

```sh
python3 main.py            # writes /output/entry.txt
OUTPUT_DIR=/tmp/out python3 main.py
```

Python standard library only. The program validates the gate itself
(1–200 characters, single line, not only whitespace) and fails loudly
instead of writing a bad file. It cleans only the *contents* of the output
directory, never the directory itself.

## Files

- `main.py` — the entry program.
- `CANDIDATES.md` — 10 candidates scored against the judge's published
  criteria in their stated order, with the field check (what the 574
  existing entries already used) and why the chosen line wins.
- `LICENSE` — MIT.
