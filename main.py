"""The Funniest Excuse for Missing a Meeting — make.fun entry.

A-tier (paidPlaces/submissionCount = 10/12 = 0.833, highest this round),
so an extra revision pass. Front titles already in the field include
"Future Me Quit", a meeting-about-cutting-meetings line, and
"The Plant Approved the Budget" — avoid that cluster.

Candidates drafted before choosing (lessons check: one concrete
complaint plus physical evidence, ending on an image/action, no theme
stated, single sentence, at most 20 words and 150 characters):
1. "I set three alarms for the meeting, and all three politely
   snoozed themselves in solidarity."
2. "My calendar marked it 'optional,' and for once in my life I
   chose to believe my calendar."
3. "I rehearsed my update in the shower, got promoted by the shampoo
   bottle, and lost track of time."
Chosen: #1 — the three alarms are the concrete evidence, and the
ending lands on the alarms' own action, not an explanation.
"""

import os

LINE = (
    "Sorry, I set three alarms, and all three snoozed themselves in "
    "solidarity, like a tiny union."
)


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
