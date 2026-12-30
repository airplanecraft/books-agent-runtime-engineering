"""Review a direct-code deployment worksheet without a cloud client.
Book: Chapter 13, section 13.2
Run: python run.py 13 plan
"""
import json
from pathlib import Path
from zipfile import ZipFile, ZIP_DEFLATED

ORDER = ["session", "runtime", "zip-object", "lab-logs"]
ROOT = Path(__file__).resolve().parent


def remaining(inventory: dict[str, str]) -> list[str]:
    return [item for item in ORDER if inventory.get(item) == "lab-owned"]


def prepare(folder: Path, package_cpu: str, passed_role: str) -> dict:
    template = json.loads((ROOT / "stack.json").read_text())
    with ZipFile(folder / "notice.zip", "w", ZIP_DEFLATED) as archive:
        archive.write(ROOT / "service.py", "service.py")
    with ZipFile(folder / "notice.zip") as archive:
        entries = archive.namelist()
        intact = archive.testzip() is None
    reasons = []
    if not intact or entries != [template["entryPoint"]]:
        reasons.append("ZIP_LAYOUT")
    if package_cpu != template["architecture"]:
        reasons.append("CPU_MISMATCH")
    if passed_role != template["executionRole"]:
        reasons.append("ROLE_MISMATCH")
    return dict(template=template, entries=entries, package_target=package_cpu,
                passed_role=passed_role, findings=reasons)
