def fits_one_node(peak_tps, measured_tps, headroom=0.5) -> bool:
    """True when the peak is at or below the share of measured capacity we allow ourselves."""
    return peak_tps <= measured_tps * headroom
