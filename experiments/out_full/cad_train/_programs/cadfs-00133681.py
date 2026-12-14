import sand3d as s3d

OUTER_RADIUS = 36.0
BORE_RADIUS = 14.2
HUB_RADIUS = 22.0
HEIGHT = 25.0
RIM_THICKNESS = 2.5
WINDOW_COUNT = 8
WINDOW_WIDTH = 12.0
WINDOW_INNER_RADIUS = HUB_RADIUS
WINDOW_OUTER_RADIUS = OUTER_RADIUS + 2.0
WINDOW_HEIGHT = HEIGHT - 2.0 * RIM_THICKNESS

wheel = s3d.cylinder("Wheel", 2 * OUTER_RADIUS, HEIGHT)
s3d.hole(wheel, 2 * BORE_RADIUS)
window_depth = WINDOW_OUTER_RADIUS - WINDOW_INNER_RADIUS
window_center_radius = (WINDOW_OUTER_RADIUS + WINDOW_INNER_RADIUS) / 2
window = s3d.box("Window cutter", window_depth, WINDOW_WIDTH, WINDOW_HEIGHT)
window = s3d.at(window, z=RIM_THICKNESS)
s3d.cut(wheel, s3d.at(window, on=s3d.ring(WINDOW_COUNT, window_center_radius)))