# Delivery keys
Run from the Runtime Lab root with Python 3.11.

    python run.py 06 demo
    python run.py 06 change
    python run.py 06 check

All inputs are fixed local fixtures. Each run saves a fresh directory under work/06.
The four compound key fields are team, recipient, original scheduled UTC minute
and edition. The receiver compares exact text on duplicate keys.
The age and window are whole minutes since first submission. The sender stops
at the window boundary. The opaque receiver has neither duplicate protection
nor a lookup operation. Only the lab observer counts its stored rows.

inbox.py (Listing 6.1) implements the receiver. main.py drives the cases.
