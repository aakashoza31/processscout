import sand3d as s3d
import math

OUTER_RADIUS = 17.0
RIM_INNER_RADIUS = 15.0
HUB_RADIUS = 8.0
BORE_RADIUS = 1.9
THICKNESS = 11.0
SPOKE_COUNT = 10
SPOKE_WIDTH = 2.0
WINDOW_ANGLE = 360.0 / SPOKE_COUNT - math.degrees(SPOKE_WIDTH / HUB_RADIUS)
CUTTER_EXTENSION = 1.0

wheel = s3d.cylinder("wheel", 2 * OUTER_RADIUS, THICKNESS)
window = s3d.extrude("window", s3d.poly([
    (0, 0),
    (RIM_INNER_RADIUS, 0),
    s3d.arc(center=(0, 0), r=RIM_INNER_RADIUS, start=0, end=WINDOW_ANGLE),
]), THICKNESS + 2 * CUTTER_EXTENSION)
window = s3d.at(window, z=-CUTTER_EXTENSION, rz=math.degrees(SPOKE_WIDTH / (2 * HUB_RADIUS)))
windows = s3d.at(window, on=s3d.ring(SPOKE_COUNT, 0))
s3d.cut(wheel, windows)
s3d.hole(wheel, 2 * BORE_RADIUS)