import sand3d as s3d
import math

OUTER_RADIUS = 30
HUB_RADIUS = 4.5
WEB_RADIUS = 9
RIM_INNER_RADIUS = 21
THICKNESS = 15
WINDOW_COUNT = 10
WINDOW_ANGLE = 20

wheel = s3d.cylinder("Wheel", OUTER_RADIUS * 2, THICKNESS)
s3d.hole(wheel, HUB_RADIUS * 2)
window_profile = s3d.poly([
    s3d.arc(center=(0, 0), r=RIM_INNER_RADIUS, start=-WINDOW_ANGLE / 2, end=WINDOW_ANGLE / 2),
    (WEB_RADIUS * math.cos(math.radians(WINDOW_ANGLE / 2)), WEB_RADIUS * math.sin(math.radians(WINDOW_ANGLE / 2))),
    s3d.arc(center=(0, 0), r=WEB_RADIUS, start=WINDOW_ANGLE / 2, end=-WINDOW_ANGLE / 2),
])
window_tool = s3d.extrude("Window cutter", window_profile, THICKNESS * 2)
window_tool = s3d.at(window_tool, z=-THICKNESS / 2)
s3d.cut(wheel, s3d.at(window_tool, on=s3d.ring(WINDOW_COUNT, 0)))