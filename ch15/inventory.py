"""Reconcile an owned resource manifest after a simulated interruption.
Book: Chapter 15, section 15.3
Run: python run.py 15 check
"""
DEPENDENCIES = {
    "schedule": ["dispatcher", "trigger-role"],
    "dispatcher": ["runtime-version", "dispatcher-role", "function-log"],
    "runtime-version": ["package-version", "runtime-role", "runtime-log"],
    "package-version": [], "function-log": [], "runtime-log": [],
    "trigger-role": [], "dispatcher-role": [], "runtime-role": [],
}


def teardown(interrupt: bool) -> dict:
    owned = list(DEPENDENCIES)
    present = set(owned + ["shared-log"])
    passes = []
    for pass_number in (1, 2):
        removed = []
        for resource in owned:
            if interrupt and pass_number == 1 and resource == "package-version":
                break
            blocked = any(resource in DEPENDENCIES.get(other, []) for other in present)
            if resource in present and not blocked:
                present.remove(resource)
                removed.append(resource)
        remaining = sorted(present.intersection(owned))
        passes.append(dict(removed=removed, remaining=remaining))
        if not remaining:
            break
    return dict(manifest=owned, passes=passes, still_present=sorted(present))
