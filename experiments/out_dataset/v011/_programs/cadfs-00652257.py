import sand3d as s3d

OUTER_DIAMETER = 50.8
INNER_DIAMETER = 45.72
LENGTH = 203.2
BEAD_AXIS_RADIUS = 25.46
SMALL_BEAD_RADIUS = 4.445
LARGE_BEAD_RADIUS = 6.35

body = s3d.tube("ParametricTube", OUTER_DIAMETER, INNER_DIAMETER, LENGTH)

def bead(center_z, radius):
    ring = s3d.torus("bead", 2 * BEAD_AXIS_RADIUS, 2 * radius)
    return s3d.at(ring, z=center_z)

s3d.join(body,
    bead(0.0, SMALL_BEAD_RADIUS),
    bead(102.73, SMALL_BEAD_RADIUS),
    bead(202.84, SMALL_BEAD_RADIUS),
    bead(193.67, LARGE_BEAD_RADIUS),
    bead(184.51, SMALL_BEAD_RADIUS))
s3d.split(body, s3d.Frame((0, 0, LENGTH)), keep="below")