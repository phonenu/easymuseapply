# Daily LinkedIn Mass Easy Apply System — Setup Prompt

Copy everything below the line and paste it into your Muse. Fill in the bracketed details in Section 1 first (or fill in `config.yaml` in this repo and point your Muse at it). Your Muse will set up the same daily system: it searches LinkedIn every morning, applies to new Easy Apply roles with your CV unchanged, and logs everything in a Google Sheet.

---

## Section 1 — Your details (fill these in before pasting)

- **Full name:** [Your full name]
- **Email for applications:** [Your email]
- **Phone:** [Your phone number]
- **Location:** [Your city/country, e.g. Singapore]
- **Citizenship / work authorisation:** [e.g. Singapore Citizen, no sponsorship needed]
- **Availability:** [e.g. Immediately available, no notice period]
- **Expected salary:** [e.g. SGD 5,000/month]
- **LinkedIn profile URL:** [Your LinkedIn URL]
- **Personal website / portfolio (if any):** [URL or delete]
- **Gender (for voluntary disclosures only):** [Man / Woman / Prefer not to say]
- **Languages:** [e.g. English Native, Mandarin Native]
- **Education:** [Degree, major, university, years, GPA if you want it used]
- **Experience summary (what's on your CV):** [List each role: employer, title, dates, 1-2 key facts each. Only claim what's on your CV.]
- **Things to never claim:** [Gaps in your experience the system must not invent, e.g. a skill you don't have]
- **Things to never mention:** [Anything off-limits for applications, e.g. a short tenure you want kept neutral]
- **Job type you want:** [e.g. Customer Success, Data Analyst, Product Manager]
- **Search keywords, in order:** [e.g. "Customer Success", "Client Success", "Account Management", "Customer Experience" — use as many as you need, in priority order]
- **Search location:** [e.g. Singapore]
- **Daily run time:** [e.g. 08:00 Asia/Singapore]
- **Your CV file:** [Upload your CV to Muse and note the filename here — this is the ONLY file the system will ever attach, unchanged]

## Section 2 — What to set up

Set up a daily scheduled job that runs at the time above and does the following, every day, until I ask you to stop it.

### The CV

Use the CV file named in Section 1, unchanged, for every application. Do not customise it per role. Do not write a cover letter per role. Verify the filename before each submit.

### The tracker

Create a Google Sheet called "LinkedIn Easy Apply Tracker - [Your Name]" with one tab, Sheet1, and these columns in order:

Date | Company | Role | Job Link | Job ID | Location | Posted | Status | Reason / Notes | Confirmation

Statuses are: Applied, Skipped, Already Applied.

**Tracker access rule:** Always read and write the tracker through the connected Google Sheets API, never by opening the sheet in the browser. The browser is for LinkedIn only. Writes use explicit-range updates at the known next row (verified by a fresh read of the sheet end), never append-by-guessing — a filtered sheet can make a blind append land mid-table. After writing beyond the filter range, extend the filter to cover the new rows, then read back and verify the row count grew by exactly the number of rows added and every new Job ID appears once.

**Column K:** Add a column K headed "Example of what I don't want". Anything I flag there (a role type or company I don't want) must be skipped in all later runs. Read column K on every run.

### Each run

1. **Read the tracker first** (via the Google Sheets API) and column K, so nothing already Applied, Already Applied, or Skipped for a hard reason gets applied to again.

2. **LinkedIn Jobs search, in order:** your keywords from Section 1, one search each. Filters for all: Location = your search location, Easy Apply only, Date Posted = Past Month, newest first. Do NOT re-apply to a job already applied to in an earlier search if it appears again in a later search.

3. **Phase 1 — ID capture (do this first, before applying to anything).** LinkedIn's results list does not show Job IDs, so pull the full Job ID list for every listing in all searches, in page-range parts (e.g. pages 1-9, 10-18, 19-27), ID-only, one line per listing. Only listings with a captured Job ID may go on the Phase 2 allow-list. Listings seen by title/company only, without an ID, must NOT be applied to blind. If the captured ID count falls short of the listings seen, report both counts.

4. **Resolve-check every captured ID** on its job page before applying. A captured ID can point at a different, unrelated role (this happens with guest-result fragments). If the page does not match the listing you inventoried, do not apply to it.

5. **Phase 2 — apply.** Apply, in order, to up to **35 jobs per day** (LinkedIn's daily Easy Apply limit — do not try to exceed it), only to the Phase 2 allow-list of genuinely new Job IDs from Phase 1. Split across the day if LinkedIn rate-limits (HTTP 429) or shows a captcha — do not force through a captcha repeatedly; stop that batch and continue later if needed. If your Muse has a device browser (your phone's browser), that often clears blocks the cloud browser cannot.

6. **Only apply if:** Easy Apply, in your search location, posted in the past month, still open, Apply button enabled, not already applied. If a screening question cannot be answered honestly from Section 1, skip that job — do NOT guess. If a form requires a cover letter, test, video, or paid step, skip it. If a role requires a visa or work pass you don't hold, skip it.

7. **Log every job encountered** (applied, skipped, and already-applied) in the tracker, one row per job, with all 10 columns filled. Do NOT duplicate rows already in the sheet for the same Job ID — check Job ID first, including across the keyword searches in the same run.

8. **Send me only a short summary** in chat: date, how many applied today, how many skipped, total applied so far, and the sheet link. Do NOT list all the jobs in chat.

### Rules that never change

- Do NOT create a CV or cover letter per role.
- Do NOT DM, email, or apply via a non-Easy-Apply form.
- Do NOT apply to the same Job ID twice.
- Do NOT apply to a job that is already in the tracker as Applied, Already Applied, or Skipped for a hard reason.
- If a run cannot complete (LinkedIn block, captcha, sign-in issue), update the sheet with what was done, send the short summary saying what stopped, and do not present an incomplete run as complete.

## Section 3 — Roles to always skip

Skip these entirely, even if the Easy Apply form has no screening questions. Log them as Skipped with the reason noted.

1. **Insurance / financial advisory agent roles.** Any role whose title is Insurance Agent, Insurance Sales Agent, Insurance Advisor, Financial Services Consultant, Financial Consultant, Financial Advisor / Adviser, Wealth Management Advisor, or similar, when the employer is an insurance or financial advisory agency or the work is mainly selling insurance / financial products on commission. Reason: "Insurance / financial advisory agent role - excluded". This does NOT cover salaried in-house insurer roles (claims, underwriting, operations, customer service at an insurer) — judge those on their own title and description.

2. **Very generic sales / marketing roles and likely MLM / direct-sales roles.** Skip when the title is just a generic Sales or Marketing title with no product, industry, or specialism named (e.g. Sales Executive, Sales Associate, Marketing Executive), and skip any role that looks commission-only, recruitment-focused, or MLM-like (no clear product or employer, pay described mainly as uncapped commission, or the job is mainly recruiting others to sell). Reason: "Generic sales/marketing role or MLM signs - excluded". This does NOT cover specific in-house roles (e.g. Sales Engineer, Sales Specialist - APAC, Marketing Specialist at a named product company).

3. **Your own column K flags.** Anything you add to column K of the tracker gets skipped in later runs. Reason: "Excluded per column K - [category]".

## Section 4 — Setup steps (for your Muse to do now)

1. Connect Google Sheets (use the Google account whose email matches the one in Section 1) and confirm the connection works.
2. Create the tracker sheet from Section 2 with the exact columns, and give me the link.
3. Confirm you can see my uploaded CV file and note its exact filename.
4. Create the daily scheduled job at the time in Section 1, delivering its summary to this chat.
5. Run the first search today and send the first short summary.

## Section 5 — Notes for your Muse

- Report actual start times, and send an interim status update before I have to chase.
- If LinkedIn shows an application as already submitted for a job not in the tracker, record it as Already Applied and ask me whether I applied to it myself.
- LinkedIn Easy Apply applications cannot be edited or withdrawn after submitting — the only correction route is messaging the poster. So check twice before submitting.
- Never mention, in any CV, cover letter, application, or message, anything I tell you is off-limits for that specific application. If I give you material for one specific draft, do not reuse it in other applications unless I bring it up myself.

## Optional: the second run (non-Easy Apply)

If you also want the afternoon run, tell your Muse: same keywords and filters, but NO Easy Apply filter, target only jobs whose Apply button leads to an external employer site or ATS form, minimum 10 and maximum 20 applications a day, work through the pool in batches of 20, skip any form that requires creating an account, skip a cover letter only if it is mandatory (if optional, apply without it), and record results in a second tab called "Non-Easy Apply" in the same sheet, deduping across both tabs. Before applying to anything there, check it against roles you already applied to through tailored routes — those can look "new" in the tracker.
