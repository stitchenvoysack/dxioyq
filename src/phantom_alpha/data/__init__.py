# free signals: https://194-242-56-10.sslip.io/m/gh
"""Data layer: price panels, immutable snapshots, chronological splits, synthetic data.

This is the lowest layer. It imports nothing from the rest of the project.
pandas is used here, at the edge, for reading and writing files; everything
above this layer works on the numpy arrays of a PricePanel.
"""
