# Setup questions — the conversational way to configure Easymuseapply

Instead of filling in `config.yaml` by hand, your Muse asks you these questions
in chat, in small batches. You answer, it writes `config.yaml` for you, shows
it back for confirmation, and then sets everything up.

If you prefer filling in a file yourself, use `config.example.yaml` instead.
Either way the result is the same `config.yaml`.

## How Muse should run this

- Ask **one batch per message**. Never dump all the questions at once.
- Mark optional questions as optional, and say what happens if skipped.
- Accept `skip` for anything optional.
- If an answer is unclear, ask once more, then use a sensible default and flag
  it in the final summary.
- **Read the CV instead of asking.** Once the user uploads their CV, pull
  education and experience from it. Only ask about things the CV does not show.
- After the last batch, show the filled-in config as a short summary and ask
  the user to confirm or correct anything. Only then write `config.yaml` and
  continue with the setup steps in `prompt/setup-prompt.md` Section 4.

## Batch 1 — The basics

1. What is your full name, as it should appear on applications?
2. What email should applications go to?
3. What phone number should applications use?
4. Where are you based? (City / country, e.g. Singapore)
5. What is your citizenship / work authorisation? (e.g. "Singapore Citizen, no
   sponsorship needed" — this decides which roles to skip.)
6. When can you start? (e.g. immediately, or a notice period.)
7. Please upload your CV now — this is the only file the system will ever
   attach, unchanged. (Muse reads education and experience from it, so you
   won't have to type those out.)

## Batch 2 — The search

8. What roles are you looking for? Give me the search keywords in priority
   order, e.g. "Customer Success", then "Client Success", then "Account
   Management". One is fine, four is fine.
9. What location should I search in? (Defaults to your location from batch 1.)
10. What time should the daily run happen? (Default 08:00 in your timezone.)
11. How many applications a day, at most? (Default 35 — that is LinkedIn's
    daily Easy Apply limit. Do not go above it.)

## Batch 3 — Profile details

Muse: only ask what the CV did not answer.

12. What salary do you expect? (e.g. SGD 5,000/month. This is what the system
    answers when a form asks.)
13. What is your LinkedIn profile URL?
14. Do you have a personal website or portfolio? (Optional — skip if none.)
15. What languages do you speak, and how well? (e.g. English Native, Mandarin
    Native. Only claim what is true.)
16. For voluntary diversity questions only: what gender should I answer?
    (Optional — skip if you prefer not to say.)
17. Is there anything I must never claim on your behalf? (Skills or
    experience you do not have — these are gaps, and the system leaves them
    as gaps rather than inventing them.)
18. Is there anything I must never mention anywhere? (e.g. a short tenure you
    want kept neutral, or anything off-limits for applications.)

## Batch 4 — What to always skip

19. Should I skip insurance / financial advisory agent roles? (Roles selling
    insurance or financial products on commission. Default: yes. Salaried
    in-house insurer roles are judged on their own merits either way.)
20. Should I skip very generic sales / marketing roles and anything that
    looks like MLM or direct sales? (Default: yes. Specific in-house roles
    like Sales Engineer are judged on their own merits either way.)
21. Is there any type of role you never want to see? (e.g. IT, events,
    accounting, marketing, recruitment, engineering. These go in tracker
    column K and are skipped in every later run. You can add more any time by
    flagging them in the sheet.)

## Batch 5 — Address and confirmation

22. Is it OK to share your home address on application forms? (Some forms
    require it. If yes, what is it? If no, roles that require an address get
    skipped.)
23. Do you also want the afternoon run? (Same searches, no Easy Apply filter —
    it follows external employer forms instead, minimum 10 and maximum 20
    applications a day. Default: no, just the morning run.)

Then show the filled-in config back as a short summary:

> Here is what I have. Tell me anything to fix, or say "looks good":
> - Name, email, phone, location, citizenship, availability
> - Keywords in order, location, run time, daily cap
> - Expected salary, LinkedIn, website, languages
> - Never claim / never mention
> - Exclusions, column K flags
> - Home address: shared / not shared
> - Afternoon run: yes / no

When the user confirms, write `config.yaml`, then continue with the setup
steps: connect Google Sheets, create the tracker, confirm the CV, create the
daily scheduled job, run the first search.
