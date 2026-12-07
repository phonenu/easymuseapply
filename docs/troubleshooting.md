# Troubleshooting

Real failure modes from running this system daily, and what to do about each.

## LinkedIn rate limit (HTTP 429)

**What it looks like:** searches or applies start failing with 429, or the
results list stops loading.

**What to do:** pause. Do not hammer the same route with identical retries.
Split the run across the day, or finish it later. Report the completed count,
the tracker total after verification, and the reason the run stopped. Never
apply to listings whose IDs were never captured just because the search was cut
short — those listings stay unapplied, not guessed.

## Captcha on submit

**What it looks like:** a captcha or bot check appears when submitting, or
submits fail with a verification error after a correct-looking answer.

**What to do:** do not force through it repeatedly. Stop that batch and
continue later. If your Muse has a device browser (your phone's browser), try
that — it often clears Cloudflare and similar blocks the cloud browser cannot.
If the verification keeps being rejected with correct answers on every browser,
the site is rejecting the verification from the automation route, not the
answers. In that case the reliable fallback is you submitting that one
application yourself from your own browser.

## ID capture falls short

**What it looks like:** Phase 1 saw 200 listings but captured only 60 IDs.

**What to do:** report both counts and limit the allow-list to the captured
new IDs. Never apply blind to a listing seen by title/company only. Try
pulling IDs in page-range parts, or click each listing to read the ID from its
URL. A short ID list is a smaller run, not a reason to guess.

## A captured ID points at the wrong job

**What it looks like:** the job page for a captured ID shows a different role,
company, or location than the listing you inventoried (this happens with
guest-result fragments).

**What to do:** do not apply to it. Resolve-check every captured ID against
its job page before applying, and drop any ID whose page does not match.

## The CV slot clears after a failed verification

**What it looks like:** after a failed submit, the Resume/CV slot shows
"No file chosen" and some fields were overwritten by the form's resume
re-analysis (name blanked, phone spacing changed, URLs altered).

**What to do:** re-attach the CV, wait for analysis, then restore the
overwritten fields and re-verify everything before trying again. Never submit
with the CV slot empty.

## Sign-in problems

**What it looks like:** the browser hits a LinkedIn auth wall, or a saved
login does not work.

**What to do:** the login agent can usually sign in with a saved login on
demand. Never ask the user to change or enter their Google password to fix a
tracker problem — the tracker is read and written through the Sheets API, not
the browser, so a browser Google sign-in is never needed for it. If the cloud
browser is signed into a different Google account than the one that owns the
tracker, that is expected: keep the browser for LinkedIn only.

## The tracker looks wrong after a write

**What it looks like:** row count did not grow by the number of rows added, a
Job ID appears twice, or new rows are invisible.

**What to do:** stop and report the mismatch. Check whether the write landed
mid-table (the filter quirk — see `docs/tracker-setup.md`). Restore from the
read-back taken before the write if anything was lost. Never report a run
complete until the read-back verifies.

## LinkedIn shows "already applied" for a job not in the tracker

**What it looks like:** a listing shows as applied, but the tracker has it as
Skipped or not at all.

**What to do:** record it as Already Applied and ask the user whether they
applied to it themselves. Do not assume this run applied it, and do not apply
again.

## Applications cannot be edited or withdrawn

LinkedIn Easy Apply submissions are final. There is no edit or withdraw. The
only correction route is messaging the job poster. This is why the system
verifies the CV filename before each submit and checks twice before submitting.

## A run stops halfway

Record what completed, update the sheet with what was done, and send the short
summary saying what stopped. Do not present an incomplete run as complete.
A stopped run still leaves a verified partial record if rows were written in
small batches during the run.
