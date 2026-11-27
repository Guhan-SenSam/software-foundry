# Phase 9: Finish

Goal: prove the whole product on the target and tell the user exactly what is and is not proven.

Do these in order. Function comes before polish.

1. **Full build and all tests** on the main branch.
2. **Full function run on the target.** Items behind a waived or still-open assumption are run on the stand-in and listed as never verified on the target; they are not counted as passing: every feature's function checklist, with real data and accounts where the feature uses them. Fix failures through a reviewed pull request.
3. **Full capture sweep**: every feature at every size and configuration, in contact sheets. Because threads already captured their own, this should find integration faults only.
4. **Design review** on the sweep (UI work), then the design documentation.
5. **Report**, `docs/workflow/final-report.md`:
   - where it stands, in three sentences;
   - what was seen working, and where;
   - what was never verified on the target;
   - known open items and parked Minor findings;
   - departures from what the user chose, each with the reason;
   - the user's checklist: numbered things to try, with the expected result;
   - how the run went: per phase, counts from the Orca run, the ledger and `docs/workflow/reviews/` (tickets, send-backs, findings by grade, fix rounds, wall time, stalls).

Keep the last section factual: counts and times, no judgement.

When the report is delivered, stop the page server (`scripts/serve_pages.sh stop`) and any dev server you started, and say so.
