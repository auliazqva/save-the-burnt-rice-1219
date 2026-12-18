# SPDX-License-Identifier: MIT
"""Save the Burnt Rice: exactly three short steps (gate: 1-280 chars).

Reasoning: (1) stopping heat + no stir/scrape prevents char spreading,
brief lidded rest uses residual steam to loosen grains without adding
water (texture-safe); (2) gentle top-down spooning into a wide bowl
saves the edible layer and leaves the brown crust/char behind;
(3) spreading thin vents steam so grains stay fluffy/separate instead
of steaming mushy, while a clean damp towel (or bread slice if handy,
the classic absorber) lifts burnt smell before a gentle fluff.
Only pot/lid/spoon/bowl/towel at hand; no gadget, shopping, or water.
"""
import os

STEPS = [
    "1. Off heat now; never stir or scrape. Lid on 2 minutes: steam loosens the good top layer.",
    "2. Spoon it gently, top-down, into a wide bowl; stop well above the brown crust.",
    "3. Spread thin, lay a clean damp towel or bread slice over 5 minutes to lift burnt smell, then fluff.",
]

def main() -> None:
    assert len(STEPS) == 3, "exactly three steps required"
    text = " ".join(STEPS)
    assert 1 <= len(text) <= 280, len(text)
    assert text.strip()
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(text)

if __name__ == "__main__":
    main()
