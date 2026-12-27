def fits_one_node(peak_tps, measured_tps, headroom=0.5) -> bool:
    """True when the peak is at or below the share of measured capacity we allow ourselves."""
    # TODO: compare the peak with the capacity you are willing to use
    return None


print(fits_one_node(120, 2700))    # want True
print(fits_one_node(1400, 2700))   # want False
