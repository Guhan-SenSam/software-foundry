# Phase 0: Preflight

This phase prevents stalls in the later phases. Run it before asking the user anything else or doing any other work.

Each step records its result in `foundry.config.md` in the project root. Create that file from `templates/config.md` if it does not exist. Before each step, check the file: if the result is already there, skip the step. Rerun a recorded step only when the user asks for it, for example "recheck my providers, I added a few". Steps 7 and 8 belong to the run, not the project, and are done every time.

1. **Providers.** List the providers available in this environment. Send each one trivial task through the same route you will use for real work (a visible worker, not a headless call). Confirm it replies and can run a shell command. Record the model ids that worked, by tier. A provider with no entry in `dispatch.md` can still be used: ask the user for its model ids and how to start an agent on it, and add both to the config.
2. **Tracker.** Check that the tracker project exists and that you can create an issue, set a status and add a dependency. If the tool cannot create projects, ask the user to create one now, by exact name.
3. **Repository.** Check that a remote exists and that you can push a branch and open a pull request. If there is no repository, ask the user whether you should create one or whether they will create it and give it to you. Do not create one unasked.
4. **Targets.** These are the only questions preflight puts to the user; ask them together, as the first question round of phase 1:
   - What are the targets (devices, browsers, environments)? There may be more than one.
   - When may agents use each one, and what must they never do on it?
   - What is the closest stand-in for each, and what does it not reproduce (real data, vendor software, real accounts)?

   Some targets need no stand-in. A browser on this machine is the target itself and can be tested directly; record the stand-in as "none". The gaps between each stand-in and its target become the function checklist in phase 6.
5. **Attribution off.** Check each provider's agent CLI for a setting that adds itself to commits or pull requests (a co-author trailer, a "generated with" line) and turn it off for this project. Confirm `git config user.name` and `user.email` are the user's. Record both in the config. `conventions.md` has the rule.
6. **Design skill.** If the work has a UI, note in the config which design skill is installed, or "none". Phase 2 uses it.
7. **Start the run.** Create the Orca run: `orchestration run-create --objective ...`.
8. **Recommend the Orchestra plugin.** Orca's own interface lists agents but draws no task graph and shows no gates. The community plugin `joneszeng.orchestra` adds a live task graph, the workers and the open gates, and lets the user answer gates from its panel. Check `orca plugin list`. If it is missing, tell the user what it adds and that it runs as a Node process with their user account's access, and install it only if they say yes: `orca plugin install joneszeng.orchestra` prints the approval command. Then `orca plugin open joneszeng.orchestra`. The skill works the same without it; gates are then raised in chat as well.

If fewer than two providers work, stop and tell the user. This skill has no single-provider mode: the debate and the reviews depend on a provider other than the author's.
