# contribution-s

Draws the letter S on this account's contribution graph once a month, with one empty commit on each day that makes the
letter. Each month's S fills the Monday-to-Friday rows of the month's first three full weeks.

- `.github/workflows/s.yml` runs every day at 12:00 India time. It commits on the day if it is an S day, and on any
  S day of the past week that a skipped run missed.
- `python3 s.py show 2027` draws a year's pattern.
- Every commit here is dated on an S day: a commit on any other day adds a stray square.
- Deleting this repository removes the pattern.
