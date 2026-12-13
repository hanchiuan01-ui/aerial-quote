from decimal import Decimal, InvalidOperation, ROUND_HALF_UP


def run(field, edit, rate, travel, equipment, markup):
    try:
        values = list(map(Decimal, (field, edit, rate, travel, equipment, markup)))
        if any(not x.is_finite() or x < 0 or x > 10**9 for x in values):
            raise ValueError("Use nonnegative amounts up to 1 billion")
        field, edit, rate, travel, equipment, markup = values
        cost = (field + edit) * rate + travel + equipment
        price = cost * (1 + markup / 100)
        return price.quantize(Decimal("0.01"), rounding=ROUND_HALF_UP)
    except InvalidOperation:
        raise ValueError("Expected decimal numbers") from None


if __name__ == "__main__":
    import sys
    try:
        print(run(*sys.argv[1:]))
    except (TypeError, ValueError, OSError) as error:
        sys.exit(str(error))
