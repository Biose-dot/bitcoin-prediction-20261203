import os

# Logika angka prediksi: retracement 50% dari penurunan $8.079
# ($58.934 -> $50.855) mendarat di $54.900; invalidasi bila penutupan di bawah $50.855.
ENTRY = (
    "Bitcoin closes Dec 6 at $54,900. The 11% crash from $58,934 to the "
    "$50,855 intraday low was driven by record ETF outflows and Fed fear, "
    "not a broken thesis; a 50% retracement of that $8,079 drop lands at "
    "$54,900. Wrong if the close breaks below $50,855."
)


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(ENTRY)
    try:
        os.chmod(path, 0o644)
    except OSError:
        pass


if __name__ == "__main__":
    main()
