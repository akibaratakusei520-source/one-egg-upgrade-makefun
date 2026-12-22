"""One egg, one seriously upgraded breakfast: a single plain-text line."""

LINE = (
    "Fry the egg low and slow in chili crisp, spoon the hot oil over the "
    "white until the edges lace, then slide it onto toast: runny yolk, "
    "crisp frills, gentle heat in every bite."
)


def main():
    assert len(LINE) <= 180, len(LINE)
    print(LINE)


if __name__ == "__main__":
    main()
