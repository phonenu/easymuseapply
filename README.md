# Easymuseapply

A daily LinkedIn mass Easy Apply system for [Muse](https://muse.ai) users. Give your Muse the setup prompt, and it searches LinkedIn every morning, applies to new Easy Apply roles with your CV unchanged, and logs everything in a Google Sheet. No per-role CV writing, no spreadsheets by hand, no re-applying to the same job twice.

Built from a system that ran daily for weeks and passed 460+ applications with a verified tracker. It is deliberately boring: inventory first, apply only to an explicit allow-list, answer every screening question honestly, and never apply blind.

## How it works

```
Every morning (or on your schedule)
  1. Read the tracker      -> what is already Applied / Skipped / Already Applied
  2. Phase 1: inventory    -> pull the full Job ID list for every listing
                              in each keyword search, ID only
  3. Phase 2: allow-list   -> genuinely new Job IDs only, exclusions applied
  4. Apply                 -> up to 35/day, same CV unchanged, no cover letter
  5. Log everything        -> every job seen, applied or skipped, in the sheet
  6. Short summary         -> counts only, never a list of jobs in chat
```

Two runs are included. The **morning Easy Apply run** is the core. The **afternoon non-Easy Apply run** is optional: same searches, no Easy Apply filter, it follows external employer forms instead, with a daily minimum of 10 and maximum of 20.

## Quickstart

1. **Paste `prompt/setup-prompt.md` into your Muse.** It asks you the setup questions in chat, in small batches — name, email, keywords, salary, exclusions, and so on — then writes your `config.yaml` from your answers and shows it back for confirmation. (Prefer filling in a file yourself? Copy `config.example.yaml` to `config.yaml`, fill it in, and point your Muse at it. Same result.)
2. **Connect Google Sheets** in Muse, using the Google account you want the tracker on.
3. **Upload your CV** to Muse when it asks. This is the only file the system will ever attach, unchanged.
4. **Ask Muse to create the daily scheduled job** using `crons/daily-easy-apply.md` (and `crons/daily-non-easy-apply.md` if you want the second run).
5. **First run:** Muse searches, applies, logs, and sends you a short summary. Check the sheet link it gives you.

## What's inside

```
easymuseapply/
├── README.md
├── LICENSE
├── config.example.yaml          # fill in your details; copy to config.yaml (git-ignored)
├── prompt/
│   ├── setup-prompt.md          # copy-paste prompt: give it to your Muse to set everything up
│   └── setup-questions.md       # the question flow Muse asks you in chat to build your config
├── skills/
│   └── mass-easy-apply-tracker-safety/
│       └── SKILL.md             # the tracker rules your Muse follows on every run
├── crons/
│   ├── daily-easy-apply.md      # template body for the morning Easy Apply run
│   └── daily-non-easy-apply.md  # template body for the afternoon non-Easy Apply run
├── docs/
│   ├── tracker-setup.md         # sheet schema, tabs, column K, the filter quirk
│   ├── troubleshooting.md       # 429s, captchas, ID capture, sign-in, Cloudflare
│   └── run-log-example.md       # what a run summary looks like
└── scripts/
    └── tracker_append.py        # optional helper: append rows by explicit range + extend filter
```

## The rules that never change

- **Inventory first, apply second.** Phase 1 pulls Job IDs only. A listing without a captured Job ID is never applied to blind.
- **One CV, unchanged.** No per-role customisation, no cover letter per role. If a form demands a cover letter, test, video, or paid step, skip the role.
- **Answer honestly or skip.** If a screening question cannot be answered from your profile, skip the job. Never guess.
- **Dedupe by Job ID.** Check the tracker before applying, across all keyword searches in the same run.
- **Tracker via the Sheets API only.** Never open the tracker in a browser. Writes use explicit-range updates, never blind append (see `docs/tracker-setup.md` for why).
- **Exclusions are yours.** Insurance/financial-advisory agent roles, generic sales/marketing and MLM-like roles, and anything you flag in tracker column K are skipped every run.
- **Applications are final.** LinkedIn Easy Apply submissions cannot be edited or withdrawn. The system checks twice before submitting, and only corrects by messaging the poster if you ask it to.

## Safety notes

- This works through LinkedIn's own Easy Apply flow and its daily cap (35/day). It does not scrape LinkedIn, bypass its limits, or submit anything you did not authorise.
- Expect LinkedIn rate limits (HTTP 429) on heavy days. The system pauses, reports honest counts, and never applies to jobs it has not identified.
- Captchas happen. The system stops that batch instead of forcing through them. A device browser (your phone's browser, if your Muse has one) often clears blocks the cloud browser cannot.
- Keep your CV and tracker private. Never commit `config.yaml`, your CV, or your tracker sheet ID to the repo.

## Contributing

Issues and pull requests welcome. If a run taught you a lesson worth keeping (a new exclusion, a new failure mode, a better ID-capture trick), add it to `docs/troubleshooting.md` or the relevant cron template.

## License

MIT. See `LICENSE`.
