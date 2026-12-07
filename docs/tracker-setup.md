# Tracker setup

The tracker is a Google Sheet. It is the system's memory: every job seen, every
decision, every confirmation. Your Muse reads and writes it through the connected
Google Sheets API only, never by opening it in a browser.

## Create the sheet

1. In Google Sheets, create a spreadsheet named `LinkedIn Easy Apply Tracker - <Your Name>`.
2. Create two tabs (the second is only needed if you run the afternoon run):
   - `Sheet1` — morning Easy Apply run
   - `Non-Easy Apply` — afternoon non-Easy Apply run
3. Put this header row in row 1 of each tab, in order:

| A | B | C | D | E | F | G | H | I | J | K |
|---|---|---|---|---|---|---|---|---|---|---|
| Date | Company | Role | Job Link | Job ID | Location | Posted | Status | Reason / Notes | Confirmation | Example of what I don't want |

4. Statuses used in column H: `Applied`, `Skipped`, `Already Applied`.
5. Add a basic filter over the header row (Data → Create a filter). If you hide
   rows by status, keep `Applied` visible; a common setup hides `Skipped` and
   `Already Applied` so the sheet shows open work, but the filter must be
   extended whenever rows are added past its range (see below).

## Column K — your running exclusion list

Column K is headed `Example of what I don't want`. Whenever a run applies to a
role type you never want again (for example IT roles, events roles, accounting
roles, marketing roles, recruitment roles, engineering roles, or a company with
no LinkedIn info), flag it there. Your Muse reads column K at the start of every
run and skips anything matching it. This is how the system learns without you
editing any prompt or cron.

## The filter quirk — read this before writing rows

Google Sheets' `values append` finds the end of the table at the last **visible**
row, not the last data row. If your filter hides trailing rows, an append can
insert new rows mid-table and push hidden rows down. The data is not lost, but
the repair is annoying.

So the system never appends blind. Every write is:

1. Read the tab to find the true last data row.
2. Write the new rows with an explicit-range `values update` at the known next
   row (rows padded to 10 values, columns A–J).
3. Extend the basic filter range to cover the new rows, preserving the existing
   filter criteria.
4. Read the tab back and verify: row count grew by exactly the number of rows
   added, every new Job ID appears once, no earlier Job ID was lost or duplicated.

`scripts/tracker_append.py` does steps 1–4 for you. Your Muse can also do them
directly through the Sheets connector.

## Verifying a run

After any run, read the tab back and check:

- Data rows = previous data rows + rows added this run.
- `Applied` count in the tab matches the summary your Muse sent.
- No Job ID appears twice.
- The newest rows are visible (not hidden by the filter).

If any check fails, stop and report the mismatch instead of reporting the run
complete. If a write ever shrinks the tracker or drops an earlier batch, restore
from the read-back taken before the write.
