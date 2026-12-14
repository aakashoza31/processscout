import sand3d as s3d
INNER_RADIUS = 44.45
OUTER_RADIUS = 50.8
THICKNESS = 3.175
TAB_HALF_WIDTH = 3.175
TAB_WIDTH = 2.0 * TAB_HALF_WIDTH
TAB_LENGTH = 6.35
TAB_CENTER_Y = -50.8
ring = s3d.extrude("Outer disk", s3d.circle(2 * OUTER_RADIUS), THICKNESS)
s3d.hole(ring, 2 * INNER_RADIUS)
tab = s3d.at(s3d.box("Tab", TAB_WIDTH, TAB_LENGTH, THICKNESS), y=TAB_CENTER_Y)
s3d.join(ring, tab)