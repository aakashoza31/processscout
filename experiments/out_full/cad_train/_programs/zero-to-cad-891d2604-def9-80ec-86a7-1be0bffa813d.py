import sand3d as s3d

BELLOWS_LENGTH = 80.0
INNER_RADIUS = 10.0
THICKNESS = 5.0
AMPLITUDE = 3.0
NUM_CONVOLUTIONS = 4

# Radial extrema of four equal bellows convolutions, alternating trough and crest.
OUTER_PROFILE = [(15, 0), (18, 10), (15, 20), (18, 30), (15, 40), (18, 50), (15, 60), (18, 70), (15, 80)]
outer = s3d.spline(OUTER_PROFILE)
bellows = s3d.revolve("Bellows", [(INNER_RADIUS, 0), outer, (0, 80), (0, 40), (INNER_RADIUS, 40)])