"""AI Stocks vs Bitcoin: One Line Entry.

Writes one sharp line predicting whether AI stocks or Bitcoin
will outperform over the next 12 months to /output/entry.txt.

Constraints:
- Line must be 180 characters or fewer (including LF).
- Must name both AI stocks and Bitcoin.
- Must commit to a side (which outperforms) rather than hedge.
- Must include at least two working numbers (a relative outperformance
  margin and a numeric mechanism).
- Line must be suitable for a general audience in English.
- ASCII preferred.
"""

# The chosen entry line — within 135-176 chars incl LF, one physical line.
# Two working numbers: 8pp outperformance margin, Bitcoin 21M supply cap.
# Mechanism: AI R&D compounds annually (no invented total).
ENTRY_LINE = (
    "AI stocks outperform Bitcoin 8pp over next 12 months "
    "on AI R&D compounds annually vs BTC's fixed 21M supply "
    "- silicon eats energy scarcity.\n"
)

import os


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    entry_path = os.path.join(out_dir, "entry.txt")
    with open(entry_path, "w", encoding="utf-8") as f:
        f.write(ENTRY_LINE)


if __name__ == "__main__":
    main()