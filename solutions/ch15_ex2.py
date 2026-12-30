"""List outstanding owned resources from two inventory snapshots.
Book: Chapter 15, section 15.3
Run: python solutions/ch15_ex2.py
"""


def outstanding(manifest: set[str], visible: set[str]) -> list[str]:
    return sorted(manifest.intersection(visible))


if __name__ == "__main__":
    owned = {"log-blue", "package-v7", "role-blue"}
    for snapshot in [{"log-blue", "shared-role"}, {"shared-role"}]:
        print(outstanding(owned, snapshot))
    print("billing pending; recheck next day")
