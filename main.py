import os
from pathlib import Path

# Three moves, in order: isolate clean grains, vent/refresh without
# adding water (so texture survives), then absorb residual smoke.
STEPS = [
    "1. Don't stir/scrape: lift only pale top rice to a wide bowl, leaving dark crust behind.",
    "2. Spread thin, fan 2 min to vent smoke; cover with damp towel 3 min—steam-refresh, no water, no mush.",
    "3. Lay bread on top 5 min to absorb burnt smell; discard it, fluff gently.",
]


def build_entry() -> str:
    entry = "\n".join(STEPS)
    assert entry.count("\n") == 2
    assert 1 <= len(entry) <= 280, len(entry)
    return entry


def main() -> None:
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(build_entry(), encoding="utf-8")


if __name__ == "__main__":
    main()
