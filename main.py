import os

ENTRY = """Iris Over Praline — inspired by La Vie Est Belle, 50.0g beginner batch (fragrance oils 10.0g + perfumer's alcohol 40.0g).
Top: blackcurrant 0.6g, pear 0.9g. Heart: iris 1.2g, jasmine 0.8g, orange blossom 0.7g. Base: praline 2.2g, vanilla 1.6g, patchouli 0.6g, tonka bean 1.4g.
It opens juicy and bright, turns powdery-floral, then dries warm and sweet. 1) Tare a clean glass bottle on a 0.1g scale; weigh base oils in first, then heart, then top, swirling 30 seconds. 2) Add the alcohol, cap, shake 1 minute. 3) Macerate 14 days in a dark cupboard at 18-22C, shaking 10 seconds daily the first week; rest 2 days, then decant into a spray bottle.
Patch test: dab a drop inside your elbow, wait 24 hours, and do not wear it if skin reddens or itches."""


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as fh:
        fh.write(ENTRY)


if __name__ == "__main__":
    main()
