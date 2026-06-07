from decimal import Decimal, ROUND_CEILING, ROUND_FLOOR


GRID_UM = Decimal("0.004")
GRID_UM_FLOAT = float(GRID_UM)


def _to_decimal(value):
    return Decimal(str(value))


def _snap(value, rounding):
    grid_count = (_to_decimal(value) / GRID_UM).to_integral_value(rounding=rounding)
    return float(grid_count * GRID_UM)


def snap_down_to_grid(value):
    return _snap(value, ROUND_FLOOR)


def snap_up_to_grid(value):
    return _snap(value, ROUND_CEILING)


def lef_rect(x1, y1, x2, y2):
    x1 = snap_down_to_grid(x1)
    y1 = snap_down_to_grid(y1)
    x2 = snap_up_to_grid(x2)
    y2 = snap_up_to_grid(y2)

    if x2 <= x1:
        x2 = snap_up_to_grid(x1 + GRID_UM_FLOAT)
    if y2 <= y1:
        y2 = snap_up_to_grid(y1 + GRID_UM_FLOAT)

    return "RECT %.3f %.3f %.3f %.3f ;" % (x1, y1, x2, y2)
