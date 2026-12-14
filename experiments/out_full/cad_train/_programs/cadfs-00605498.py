import sand3d as s3d
import math

LEFT_X = -18.99
RIGHT_X = 5.01
BOTTOM_Y = 0.0
TOP_Y = 10.0
GROOVE_CENTER_X = -6.99
GROOVE_RADIUS = 8.3
EXTRUSION_DEPTH = 120.0
EXTRUSION_OFFSET = 25.0
PART_WIDTH = RIGHT_X - LEFT_X
PART_HEIGHT = TOP_Y - BOTTOM_Y

profile = s3d.poly([
    (LEFT_X, BOTTOM_Y),
    (LEFT_X, TOP_Y),
    (RIGHT_X, TOP_Y),
    (RIGHT_X, BOTTOM_Y),
    (GROOVE_CENTER_X + GROOVE_RADIUS, BOTTOM_Y),
    s3d.arc(center=(GROOVE_CENTER_X, BOTTOM_Y), r=GROOVE_RADIUS, start=0, end=180),
])
part = s3d.extrude("ParametricGroovedSolid", profile, EXTRUSION_DEPTH)
part = s3d.at(part, x=(LEFT_X + RIGHT_X) / 2, y=(BOTTOM_Y + TOP_Y) / 2)