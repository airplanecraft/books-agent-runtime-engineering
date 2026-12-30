"""Choose a host from a changed interaction requirement.
Book: Chapter 13, section 13.3
Run: python solutions/ch13_ex1.py
"""


def host(interactive: bool, fits_function: bool) -> str:
    if interactive:
        return "managed session"
    if fits_function:
        return "scheduled function"
    return "review job duration"


if __name__ == "__main__":
    print(host(False, True))
    print("External evidence: task record and receiver receipt")
