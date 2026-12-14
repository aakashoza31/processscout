import sand3d as s3d
OUTER_RADIUS = 38.1
INNER_RADIUS = 31.75
RING_THICKNESS = 6.35
ROD_RADIUS = 2.54
ROD_CIRCLE_RADIUS = 34.925
ROD_COUNT = 8
START_OFFSET = 25.4
ROD_LENGTH = 69.85
OVERLAP = 0.01

lower = s3d.extrude("lower ring", s3d.circle(OUTER_RADIUS * 2), RING_THICKNESS)
s3d.hole(lower, INNER_RADIUS * 2)
lower = s3d.at(lower, z=START_OFFSET)
upper = s3d.extrude("upper ring", s3d.circle(OUTER_RADIUS * 2), RING_THICKNESS)
s3d.hole(upper, INNER_RADIUS * 2)
upper = s3d.at(upper, z=START_OFFSET + RING_THICKNESS + ROD_LENGTH)
rods = s3d.at(s3d.cylinder("rod", ROD_RADIUS * 2, ROD_LENGTH + 2 * OVERLAP), on=s3d.ring(ROD_COUNT, ROD_CIRCLE_RADIUS), z=START_OFFSET + RING_THICKNESS - OVERLAP)
s3d.join(lower, upper, rods)