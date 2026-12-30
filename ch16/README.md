# Recover a Stock Alert

From the Runtime Lab root run `python run.py 16 demo`, `python run.py 16 change` or `python run.py 16 check` for the supplied W17 handoff sheets and the open starter check. All files are local. Save the absolute directory printed by demo and pass it to change with `--resume`. An existing snapshot stays intact. A fresh folder contains sender, destination, sources, resources and report JSON plus a redacted CSV decision sheet.

Copy starter/ to my-alert/ at the lab root. Implement policy.py, then run `python my-alert/run_policy.py check`. The launcher resolves the policy relative to itself. The sample sources and contracts are references. The runner builds independent variations of those input rows. Use `python run.py 16 check --resume "/absolute/path/to/my-alert"` to grade that directory. On check, open the per-case folders. Do not distribute the raw fixture rows as an audit sheet. Remove only your own work/16 trial folders after saving your submission.

runtime.py (Listing 16.1) defines the lookup key. grade.py checks state and reasons. fixture.py creates the two ledgers and the interrupted attempt. main.py copies and resumes snapshots. No cloud configuration or credentials are required.
