"""Kitchen Perfumery: an inspired-by La Vie Est Belle recipe.

Writes one short DIY perfume recipe to /output/entry.txt as UTF-8.
The blend is an original creation built only from the fragrance's
public notes; it is not the proprietary formula. Standard library
only, no network, no stdin.
"""

from pathlib import Path

ENTRY = """Kitchen Perfumery: Inspired-by La Vie Est Belle (30 g batch)
An original DIY blend from public notes only — not the proprietary formula.

Weigh (0.01 g scale):
Top: blackcurrant accord 0.80 g, pear accord 0.70 g.
Heart: iris accord 0.90 g, jasmine accord 1.00 g, orange blossom accord 0.80 g.
Base: praline accord 0.60 g, vanilla accord 0.50 g, patchouli oil 0.20 g, tonka bean accord 0.50 g.
Carrier: perfumer's alcohol 24.00 g.
Total: 30.00 g (20% fragrance).

Mix: Add accords to a clean glass vial, add alcohol, cap and swirl 1 minute. Rest 24 h, swirl, then macerate 2 weeks in a cool dark place, swirling daily. Filter if cloudy (coffee filter), bottle, rest 48 h before use.

Safety: Patch-test one drop on inner elbow; wait 24 hours, stop if irritation occurs."""


def main() -> None:
    text = ENTRY.strip()
    if not text:
        raise ValueError("entry is blank")
    if not 1 <= len(text) <= 800:
        raise ValueError(f"entry length {len(text)} outside gate 1-800")

    out = Path("/output/entry.txt")
    out.parent.mkdir(parents=True, exist_ok=True)
    data = text.encode("utf-8")
    out.write_bytes(data)

    read_back = out.read_bytes()
    if read_back != data:
        raise RuntimeError("read-back mismatch: written bytes differ")


if __name__ == "__main__":
    main()
