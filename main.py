"""Write the SOL tomorrow one-line call to /output/entry.txt."""

from pathlib import Path

ENTRY = (
    "SOL closes Thursday at $58.90: dealers short Friday-expiry Deribit "
    "$60 puts delta-hedge by selling spot under $61; spiking gamma "
    "forces selling through $60."
)


def main() -> None:
    try:
        out_dir = Path("/output")
        out_dir.mkdir(parents=True, exist_ok=True)
    except OSError:
        out_dir = Path(__file__).resolve().parent / "output"
        out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(ENTRY, encoding="utf-8")
    print(ENTRY)
    print(len(ENTRY))


if __name__ == "__main__":
    main()
