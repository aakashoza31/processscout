import sand3d as s3d

OUTER_RADIUS = 50.895
HOLE_RADIUS = 5
TAB_HALF_WIDTH = 55
TAB_TOP_Y = -40
TAB_BOTTOM_Y = -70
THICKNESS = 3.175

body = s3d.extrude("body", s3d.circle(2 * OUTER_RADIUS), THICKNESS)
tab = s3d.at(s3d.box("lower extension", 2 * TAB_HALF_WIDTH, TAB_TOP_Y - TAB_BOTTOM_Y, THICKNESS), y=(TAB_TOP_Y + TAB_BOTTOM_Y) / 2)
s3d.join(body, tab)
s3d.hole(body, 2 * HOLE_RADIUS)
