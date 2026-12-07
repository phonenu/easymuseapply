# Mass Easy Apply Tracker Safety

## Keep the tracker on the connected route

- Read and write the application tracker only through the connected Google Sheets route described in the Google Sheets connector doc.

- Never open the tracker sheet in a browser, and never ask the user to sign in to Google in the browser for a tracker run.

- Use the browser only for the job site itself, such as LinkedIn, and keep tracker reads and writes out of the browser session.

- If the connected Sheets route is not available, stop the tracker step and report that state instead of switching to a browser sheet view.

## Read the current skip list before applying

- Read the user's current exclusion list or exclusion column in the tracker at the start of every run, before you apply to any role.

- Apply the list exactly as read in that run, including any category the user flagged since the last run.

- Never work from a remembered exclusion list when a current list exists in the tracker.

- Keep the list itself in the tracker and in memory, and do not copy its entries into this skill.

## Inventory first, then apply to the allow-list

- Build the full candidate inventory from every search in the run before you apply to any role, and dedupe Job IDs across the searches.

- Pull the full Job ID list for every listing in both searches in page range parts, ID only, before you apply to any role.

- Do not apply to a listing whose Job ID you have not captured.

- If the captured ID count falls short of the listings seen, report both counts and limit the allow list to the captured new IDs.

- Resolve-check each captured Job ID against its job page before applying. A captured ID can point at a different, unrelated role; if the page does not match the inventoried listing, do not apply to it.

- For each candidate Job ID, record whether the tracker already holds that ID and any earlier skip reason, status or form answer recorded for it.

- Apply only to Job IDs on an explicit allow-list of genuinely new IDs with no earlier skip reason in the tracker.

- Never apply to a Job ID that carries an earlier skip reason unless you re-verify the current form answers against that skip reason in this run and can answer every form question honestly.

- If the form asks the question that caused an earlier skip or discard, re-verify that answer before applying, and skip the role and record the reason again when you cannot answer honestly.

- If the job site shows a role as already applied while the tracker holds it as skipped, record it as a site-side applied state to confirm with the user rather than assuming this run applied it.

## Write the tracker without overwriting it

- Read the current tracker rows and record the row count and the set of existing Job IDs before you apply to any role.

- Append new application rows only, and do not rewrite, clear or replace a range that already holds earlier batches.

- Write new rows with an explicit-range update at the known next row (verified by a fresh read of the sheet end). Never use blind append while the sheet has a filter: the append API finds the table end at the last visible row, so with hidden rows it can insert new rows mid-table.

- Read the tracker back after each write and confirm the row count grew by the number of rows you added.

- Confirm every new Job ID appears once and no earlier Job ID was lost or duplicated before you report the run as complete.

- After you append rows beyond the range the tracker filter covers, extend the filter to cover the new rows before you report the run complete.

- Check the status filter does not hide the rows you just added, and read back that the new dates are selectable and the new rows are visible.

- If you cannot extend or verify the filter through the connected route, report that state plainly instead of reporting the run complete.

- If a write would shrink the tracker or drop an earlier batch, stop, restore from the read-back you took, and report the mismatch plainly.

## Report progress and stop cleanly

- Send a short interim status once the run is under way and again when it stops, so the user does not have to chase the run for a update.

- Take any start time you report from the run record itself, and never from a scheduler claim or a remembered time.

- If a start time you already reported turns out wrong, correct it plainly in the next status instead of repeating it.

- Stop at the daily application cap the user set and at any site rate limit, and record only the applications that actually completed.

- When a rate limit or a failed worker stops the run early, report the completed count, the tracker total after verification and the reason the run stopped.

- Keep the final summary to the applied count, the skipped count and the verified tracker total, and name any repair you had to make.

- Treat a submitted Easy Apply application as final on the job site, since it cannot be edited or withdrawn there, and correct it only by messaging the job poster through InMail when the user asks for a correction.

## Available connectors

- Google Sheets, for reading and appending tracker rows through the connected account and reading them back to verify a write.

- Use your Muse's connector search to find other connectors and skill search to find related skills.

- If nothing here fits, look on the web for a maintained API or MCP server and set it up with a custom connector, or build a custom connector.

## Alternatives for better results

- Write tracker rows in small batches during a long run, so a stopped run still leaves a verified partial record instead of nothing.

- Keep the pre-run row count and Job ID set in the run notes, so a post-run read-back can prove exactly what changed.
