#!/usr/bin/env python3
"""Append rows to the Easymuseapply tracker safely.

Optional helper. Your Muse can do the same steps directly through the
connected Google Sheets API; this script just packages them so they are done
the same way every time.

Why this exists: Google Sheets' `values append` finds the table end at the
last VISIBLE row, not the last data row. With a filter hiding trailing rows,
a blind append can insert new rows mid-table. So this script:

  1. Reads the tab to find the true last data row.
  2. Writes the new rows with an explicit-range `values update` at the
     known next row (rows padded to 10 values, columns A-J).
  3. Extends the tab's basic filter to cover the new rows, preserving the
     existing filter criteria.
  4. Reads the tab back and verifies the row count grew by exactly the
     number of rows added, with no duplicate Job IDs.

Usage:
    python3 tracker_append.py --spreadsheet-id <ID> --tab "Sheet1" \\
        --rows-file rows.json

rows.json is a JSON list of rows, each a list of up to 10 values:
    [["2026-12-07", "Example Corp", "Client Advisor", "https://...",
      "4490000000", "Singapore", "2 days ago", "Applied",
      "Easy Apply", "Application submitted"], ...]

Requires the Muse Google Sheets CLI at /opt/hatch/bin/hatch_gws_cli.
Prints a short verification summary and exits non-zero on any mismatch.
"""

import argparse
import json
import subprocess
import sys

CLI = "/opt/hatch/bin/hatch_gws_cli"
N_COLS = 10  # columns A-J; column K is the user's exclusion list, untouched


def cli(*args):
    proc = subprocess.run([CLI, *args], capture_output=True, text=True)
    if proc.returncode != 0:
        raise RuntimeError(f"{' '.join(args)}\n{proc.stderr.strip()}")
    return json.loads(proc.stdout)


def sheets_get(spreadsheet_id, range_):
    return cli("sheets", "spreadsheets", "values", "get", "--params",
               json.dumps({"spreadsheetId": spreadsheet_id, "range": range_}))


def sheets_update(spreadsheet_id, range_, rows):
    return cli("sheets", "spreadsheets", "values", "update", "--params",
               json.dumps({"spreadsheetId": spreadsheet_id, "range": range_,
                           "valueInputOption": "RAW"}),
               "--json",
               json.dumps({"range": range_, "majorDimension": "ROWS",
                           "values": rows}))


def spreadsheet_get(spreadsheet_id):
    return cli("sheets", "spreadsheets", "get", "--params",
               json.dumps({"spreadsheetId": spreadsheet_id}))


def batch_update(spreadsheet_id, requests):
    return cli("sheets", "spreadsheets", "batchUpdate", "--params",
               json.dumps({"spreadsheetId": spreadsheet_id}),
               "--json", json.dumps({"requests": requests}))


def main():
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("--spreadsheet-id", required=True)
    ap.add_argument("--tab", required=True)
    ap.add_argument("--rows-file", required=True)
    args = ap.parse_args()

    with open(args.rows_file) as fh:
        rows = json.load(fh)
    rows = [(list(r) + [""] * N_COLS)[:N_COLS] for r in rows]
    if not rows:
        print("No rows to append.")
        return 0

    # 1. True last data row (header is row 1).
    before = sheets_get(args.spreadsheet_id, f"{args.tab}!A1:K10000")
    values = before.get("values", [])
    last_row = len(values)  # last data row index (1-based, incl. header)
    next_row = last_row + 1

    # 2. Explicit-range write at the known next row.
    rng = f"{args.tab}!A{next_row}:J{next_row + len(rows) - 1}"
    result = sheets_update(args.spreadsheet_id, rng, rows)
    if result.get("updatedRows") != len(rows):
        print(f"WRITE MISMATCH: expected {len(rows)} rows, "
              f"got {result.get('updatedRows')}", file=sys.stderr)
        return 1

    # 3. Extend the basic filter, preserving its criteria.
    meta = spreadsheet_get(args.spreadsheet_id)
    for sheet in meta.get("sheets", []):
        props = sheet.get("properties", {})
        if props.get("title") != args.tab:
            continue
        filt = sheet.get("basicFilter")
        if not filt:
            print("No basic filter on this tab; skipping filter extension.")
            break
        new_end = next_row + len(rows) - 1  # endRowIndex is exclusive
        if filt["range"].get("endRowIndex", 0) >= new_end:
            print("Filter already covers the new rows.")
            break
        filt["range"]["endRowIndex"] = new_end
        batch_update(args.spreadsheet_id,
                     [{"setBasicFilter": {"filter": filt}}])
        print(f"Filter extended to row {new_end - 1}.")
        break

    # 4. Read back and verify.
    after = sheets_get(args.spreadsheet_id, f"{args.tab}!A1:K10000")
    after_values = after.get("values", [])
    expected = len(values) + len(rows)
    if len(after_values) != expected:
        print(f"ROW COUNT MISMATCH: expected {expected} rows, "
              f"got {len(after_values)}", file=sys.stderr)
        return 1
    job_ids = [r[4] for r in after_values[1:] if len(r) > 4 and r[4]]
    if len(job_ids) != len(set(job_ids)):
        print("DUPLICATE JOB ID detected after write.", file=sys.stderr)
        return 1
    new_ids = [r[4] for r in after_values[next_row - 1:] if len(r) > 4]
    print(f"OK: {len(rows)} rows written at {args.tab}!A{next_row}, "
          f"{len(after_values) - 1} data rows total, "
          f"{len(job_ids)} unique Job IDs, new IDs: {new_ids}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
