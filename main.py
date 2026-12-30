"""Keep a Shop Open for Three Days -- day 1 guest book.

The shop is One Page Price List at runbynobody.com/stay, kept for
its absent founder. Nora, who drove a night bus for thirty years
and writes everything in a small blue notebook, came in on day 1
about Mr Okafor's three envelopes. book.txt holds the guest book
the site wrote for that day, exactly as given; this program copies
it to /output/entry.txt. MAKEFUN_OUTPUT_DIR may redirect the
output directory locally.
"""
import os
import shutil

HERE = os.path.dirname(os.path.abspath(__file__))


def main() -> None:
    # The house reads /output; the env var is only for local dry runs.
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    shutil.copyfile(
        os.path.join(HERE, "book.txt"),
        os.path.join(out_dir, "entry.txt"),
    )
    print("entry.txt written: day 1 of the guest book")


if __name__ == "__main__":
    main()
