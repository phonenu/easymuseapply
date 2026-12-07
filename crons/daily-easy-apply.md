# Daily Easy Apply run — cron template

How to install: fill in every `{{PLACEHOLDER}}` from your `config.yaml`, then ask
your Muse to create a daily scheduled job with this text as the job body, running
at `{{EASY_APPLY_RUN_TIME}}` in `{{TIMEZONE}}`, delivering its summary to your chat.

---

Daily LinkedIn mass Easy Apply run for {{FULL_NAME}}. Runs daily at {{EASY_APPLY_RUN_TIME}} {{TIMEZONE}}, until I ask to stop it.

CV to use, unchanged: {{CV_FILE}}
Tracker sheet: "{{TRACKER_SHEET_NAME}}", tab {{EASY_APPLY_TAB}}, columns: Date | Company | Role | Job Link | Job ID | Location | Posted | Status | Reason / Notes | Confirmation. Statuses: Applied, Skipped, Already Applied.

TRACKER ACCESS: Always read and write the tracker via the connected Google Sheets API, never by opening the sheet in the browser. The browser is for LinkedIn only. The main agent supplies the Job IDs already in the tracker and appends the day's rows via the API.

Profile details to use on every form:
- Name {{FULL_NAME}}, Email {{EMAIL}}, Phone {{PHONE}}, Location {{LOCATION}}
- Home address: {{HOME_ADDRESS}} — only if you are comfortable sharing it on application forms; otherwise leave address questions blank and skip roles that require it.
- {{CITIZENSHIP}}
- {{AVAILABILITY}}
- Expected salary {{EXPECTED_SALARY}}
- LinkedIn {{LINKEDIN_URL}}, Website {{WEBSITE}}
- Gender {{GENDER_VOLUNTARY}} (voluntary only)
- Languages: {{LANGUAGES}}
- Education: {{EDUCATION}}. Answer Yes to "Have you completed Bachelor's Degree?" if true.
- Experience from CV: {{EXPERIENCE_SUMMARY}}
- Never claim: {{NEVER_CLAIM}}
- Never mention: {{NEVER_MENTION}}

Each run:
1. Read the tracker sheet first ({{EASY_APPLY_TAB}}) and the seen-jobs log, to avoid re-applying to anything already Applied / Already Applied / Skipped for a hard reason. Read it via the connected Google Sheets API, never by opening it in the browser (see TRACKER ACCESS above). Also read tracker column K ("Example of what I don't want") on every run: any Job ID or role type flagged there must be skipped in later runs, and never re-applied to.
2. LinkedIn Jobs search, keyword searches in order: {{KEYWORDS_IN_ORDER}}. Filters for all: Location {{LOCATION}}, Easy Apply only, Date Posted {{DATE_POSTED}}. Newest first. Do NOT re-apply to a job already applied to in an earlier search if it appears again in a later search. PHASE 1 ID CAPTURE: LinkedIn's results list does not show Job IDs, so do NOT rely on opening detail panes one by one. Instead, get the full Job ID list for every listing in all searches, in page-range parts (for example pages 1-9, 10-18, 19-27), ID-only, one line per listing. Only listings with a captured Job ID may go on the Phase 2 allow-list; listings seen by title/company only, without an ID, must NOT be applied to blind. If the captured ID count falls short of the listings seen, report both counts.
3. Resolve-check each captured Job ID against its job page before applying. A captured ID can point at a different, unrelated role. If the page does not match the inventoried listing, do not apply to it.
4. Apply, in order, up to {{EASY_APPLY_DAILY_CAP}} jobs per day, only to the Phase 2 allow-list of genuinely new Job IDs from Phase 1. LinkedIn's daily Easy Apply limit is 35 — do not try to exceed it. Split across the day if LinkedIn rate-limits / captchas — do not force through a captcha repeatedly, stop that batch and continue later if needed. If your Muse has a device browser (your phone's browser), that often clears blocks the cloud browser cannot. Use the CV file above ONLY, verify filename before each submit.
5. Only apply if Easy Apply, {{LOCATION}}, past month, still open, enabled Apply, not already applied. If a screening question cannot be answered honestly from the profile above, skip that job, do NOT guess. If a form requires a cover letter, test, video, or paid step, skip. If a role requires a visa / work pass you do not hold, skip. EXCLUSION: skip insurance agent / financial advisory agent roles entirely. This covers any role whose title is Insurance Agent, Insurance Sales Agent, Insurance Advisor, Insurance Sales Consultant, Financial Services Consultant, Financial Consultant, Financial Advisor / Adviser, Wealth Management Advisor, or similar, when the employer is an insurance or financial advisory agency or the description is primarily selling insurance / financial products on commission. Log these as Skipped with Reason/Notes "Insurance / financial advisory agent role - excluded". Do not apply to them even if the Easy Apply form has no screening questions. Do NOT extend this exclusion to salaried in-house insurance company roles (for example claims, underwriting, operations, customer service at an insurer) — those are judged on their own title and description. EXCLUSION: skip very generic sales / marketing roles and likely MLM / direct-sales roles. Skip when the title is just a generic Sales or Marketing title with no product, industry, or specialism named (for example Sales Executive, Sales Associate, Sales Consultant, Sales Employee, Marketing Executive, Marketing Associate, Sales and Marketing Representative), and skip any role that looks commission-only, recruitment-focused, or MLM-like (for example no clear product or employer, pay described mainly as uncapped commission, or the job is mainly recruiting others to sell). Do NOT extend this exclusion to specific in-house roles (for example Sales Engineer, Sales Specialist - APAC, Marketing Specialist at a named product company) — those are judged on their own title and description. Log these as Skipped with Reason/Notes "Generic sales/marketing role or MLM signs - excluded". EXCLUSION (tracker column K "Example of what I don't want"): skip the role types flagged there entirely, even if the Easy Apply form has no screening questions. Log these as Skipped with Reason/Notes "Excluded per column K - [category]". Also skip a company with no information on LinkedIn (no LinkedIn page / no info).
6. Append EVERY job encountered (applied and skipped, plus already-applied) to the tracker sheet, one row per job, with Date, Company, Role, Job Link, Job ID, Location, Posted, Status, Reason/Notes, Confirmation. Do NOT duplicate rows already in the sheet for the same Job ID — check Job ID first, including across the keyword searches in the same run. Append via the connected Google Sheets API with an explicit-range update at the known next row (verified by a fresh read of the sheet end), never blind append and never by opening the sheet in the browser (see TRACKER ACCESS above). After writing beyond the filter range, extend the filter to cover the new rows, then read back and verify the row count grew by exactly the number of rows added.
7. Send ONLY a short summary message in this chat: date, how many applied today, how many skipped, total applied so far in the sheet, and a reminder to check the sheet. Link the sheet. Do NOT list all jobs in chat.
8. Do NOT create a CV or cover letter per role. Do NOT DM, email, or apply via a non-Easy-Apply form. Do NOT apply to the same Job ID twice.

Runs until I ask to stop it. If a run cannot complete (LinkedIn block, captcha, sign-in issue), update the sheet with what was done, send the short summary saying what stopped, and do not present an incomplete run as complete.
