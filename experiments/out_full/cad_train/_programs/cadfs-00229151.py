import sand3d as s3d

INNER_RADIUS = 32.5
OUTER_RADIUS = 38.0
HEIGHT = 15.0
OFFSET = 25.0
SWEEP_ANGLE = 250.0
START_ANGLE = -55.0

band = s3d.extrude("C-shaped band", [s3d.arc(center=(0, 0), r=OUTER_RADIUS, start=START_ANGLE, end=START_ANGLE + SWEEP_ANGLE), s3d.arc(center=(0, 0), r=INNER_RADIUS, start=START_ANGLE + SWEEP_ANGLE, end=START_ANGLE)], HEIGHT)
s3d.at(band, z=OFFSET)