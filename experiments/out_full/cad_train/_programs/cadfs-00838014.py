import sand3d as s3d
OUTER_RADIUS = 32.42
INNER_RADIUS = 30.5
SPOKE_HALF_WIDTH = 5.0
SPOKE_HEIGHT = 3.0
RING_HEIGHT = 23.0
WINDOW_HALF_WIDTH = 15.0
WINDOW_BOTTOM = 4.0
WINDOW_TOP = 19.0
EDGE_RADIUS = 1.0

body = s3d.tube("ring", 2 * OUTER_RADIUS, 2 * INNER_RADIUS, RING_HEIGHT)
vertical = s3d.box("vertical spoke", 2 * SPOKE_HALF_WIDTH, 2 * OUTER_RADIUS, SPOKE_HEIGHT)
horizontal = s3d.box("horizontal spoke", 2 * OUTER_RADIUS, 2 * SPOKE_HALF_WIDTH, SPOKE_HEIGHT)
s3d.join(body, vertical, horizontal)
window = s3d.at(s3d.box("window cutter", 2 * (OUTER_RADIUS + 5.0), 2 * WINDOW_HALF_WIDTH, WINDOW_TOP - WINDOW_BOTTOM), z=WINDOW_BOTTOM)
window_y = s3d.at(s3d.box("window cutter y", 2 * WINDOW_HALF_WIDTH, 2 * (OUTER_RADIUS + 5.0), WINDOW_TOP - WINDOW_BOTTOM), z=WINDOW_BOTTOM)
s3d.cut(body, window, window_y)
s3d.soften(body, EDGE_RADIUS, angle=30)