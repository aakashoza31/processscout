import sand3d as s3d

HALF_LENGTH = 76.2
BAR_HALF_WIDTH = 1.27
BAR_WIDTH = 2 * BAR_HALF_WIDTH
DEPTH = 2.54
RING_OUTER_RADIUS = 12.7
SHELL_THICKNESS = 2.54
RING_INNER_RADIUS = RING_OUTER_RADIUS - SHELL_THICKNESS
SEGMENTS = 96

horizontal_bar = s3d.box("horizontal bar", 2 * HALF_LENGTH, BAR_WIDTH, DEPTH)
vertical_bar = s3d.box("vertical bar", BAR_WIDTH, 2 * HALF_LENGTH, DEPTH)
ring = s3d.tube("ring", 2 * RING_OUTER_RADIUS, 2 * RING_INNER_RADIUS, DEPTH)
s3d.join(horizontal_bar, vertical_bar, ring)