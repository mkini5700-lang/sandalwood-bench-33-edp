#!/usr/bin/env python3
"""Write a Santal 33-inspired DIY perfume formula (inspired-by only, not
Le Labo's own formula) to ENTRY_OUTPUT, default /output/entry.txt.

Arithmetic, checked by asserts below:
  top 0.12 + heart 0.60 + base 1.28 = 2.00 g concentrate
  2.00 g concentrate + 8.00 g ethanol = 10.00 g finished, 20% EDP
Gate: output text must be 1-1000 characters.
"""
import os
import tempfile

TOP = [("cardamom oil", 0.08), ("bergamot FCF", 0.04)]
HEART = [
    ("alpha-isomethyl ionone", 0.28),
    ("beta-ionone", 0.12),
    ("orris accord", 0.08),
    ("Virginia cedar", 0.12),
]
BASE = [
    ("Polysantol", 0.47),
    ("Sandalore", 0.18),
    ("Australian sandalwood", 0.12),
    ("Iso E Super", 0.24),
    ("ambroxan", 0.04),
    ("Suederal LT leather", 0.06),
    ("ethylene brassylate musk", 0.17),
]
ETHANOL_G = 8.00


def total(notes):
    return round(sum(g for _, g in notes), 2)


def fmt(notes):
    return ", ".join(f"{name} {g:.2f}" for name, g in notes)


def build_text():
    top, heart, base = total(TOP), total(HEART), total(BASE)
    concentrate = round(top + heart + base, 2)
    finished = round(concentrate + ETHANOL_G, 2)
    # Internal consistency: every gram in the printed formula must add up.
    assert (top, heart, base) == (0.12, 0.60, 1.28), (top, heart, base)
    assert concentrate == 2.00 and finished == 10.00
    assert abs(concentrate / finished - 0.20) < 1e-9  # 20% EDP dilution
    # Sandalwood materials lead the concentrate (0.47+0.18+0.12 = 0.77 g).
    assert round(0.47 + 0.18 + 0.12, 2) == 0.77
    lines = [
        "Sandalwood Bench No.33 (inspired-by Santal 33, not Le Labo's own): "
        "creamy sandalwood, iris, cedar-leather.",
        f"Top 0.12 g: {fmt(TOP)}.",
        f"Heart 0.60 g: {fmt(HEART)}.",
        f"Base 1.28 g: {fmt(BASE)}.",
        "Dilution: 0.12+0.60+1.28=2.00 g concentrate + 8.00 g perfumer's "
        "ethanol 96% = 10.00 g EDP at 20%.",
        "Method: 0.01 g scale, tare each addition. Pre-dissolve solids "
        "(ambroxan, musk) in part of the ethanol, warm water bath, no flame. "
        "Add base, heart, top, then remaining ethanol; cap, shake. Macerate "
        "2 weeks dark/cool, shake daily week 1; chill, paper-filter if hazy, "
        "rest 3-7 days.",
        "Safety: check SDS/IFRA leave-on limits; ionones/cardamom can sensitise "
        "some. Patch-test inner elbow 24 h; stop if itching/redness. Avoid "
        "broken skin, eyes, flame. Not proven safe for everyone.",
    ]
    text = "\n".join(lines) + "\n"
    assert 1 <= len(text) <= 1000, len(text)
    return text


def main():
    out = os.environ.get("ENTRY_OUTPUT", "/output/entry.txt")
    text = build_text()
    directory = os.path.dirname(os.path.abspath(out))
    os.makedirs(directory, exist_ok=True)
    fd, tmp = tempfile.mkstemp(dir=directory, prefix=".entry-", suffix=".tmp")
    try:
        with os.fdopen(fd, "w", encoding="utf-8") as fh:
            fh.write(text)
        os.chmod(tmp, 0o644)
        os.replace(tmp, out)  # atomic publish
    except BaseException:
        if os.path.exists(tmp):
            os.unlink(tmp)
        raise


if __name__ == "__main__":
    main()
