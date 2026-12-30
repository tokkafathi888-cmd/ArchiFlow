"""Preliminary rectangular parking layout estimator, not a code compliance tool."""
import math

def calculate_parking(length, width, stall_width=2.5, stall_depth=5.0, aisle_width=6.0):
    values = (length, width, stall_width, stall_depth, aisle_width)
    if any(not math.isfinite(v) or v <= 0 for v in values):
        raise ValueError('All dimensions must be finite and positive.')
    modules = math.floor(width / (2 * stall_depth + aisle_width))
    remaining = width - modules * (2 * stall_depth + aisle_width)
    rows = 2 * modules + int(remaining >= stall_depth + aisle_width)
    return {'area_m2': length * width, 'rows': rows, 'spaces': rows * math.floor(length / stall_width)}

# Excludes ramps, end turning areas, accessible spaces, columns and setbacks.
