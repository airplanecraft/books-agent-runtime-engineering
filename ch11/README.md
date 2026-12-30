# Tenant Isolation and Tool Permissions

From Runtime Lab, run `python run.py 11 demo`, `python run.py 11 change`, and `python run.py 11 check`. Each prints its report directory. Every run starts with fresh in-memory records. Remove its directory to discard its report.

- policy.py (Listing 11.1) defines trusted fixture contexts, grants, two scoped records and the tool.
- main.py builds the three scenarios and records their results.
- ../solutions/ch11_ex1.py and ../solutions/ch11_ex2.py exercise a missing local task and note permissions.
