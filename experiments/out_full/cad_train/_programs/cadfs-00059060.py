import sand3d as s3d
import math
OUTER_X = 70.64
OUTER_Y = 51.7525
INNER_X = 67.03
INNER_Y = 49.2125
WALL_HEIGHT = 25.4
WALL_THICKNESS = 3.0
BRACE_RADIUS = 6.35
BRACE_Z = WALL_HEIGHT / 2.0
BRACE_LENGTH = math.sqrt(110.0 ** 2 + 70.0 ** 2)
# Source-defined corners of the outer and inner flattened hexagons, rounded to 0.01 mm.
OUTER_HEX_CORNERS = [(-OUTER_X, 0.0), (-18.51, OUTER_Y), (18.51, OUTER_Y), (OUTER_X, 0.0), (18.51, -OUTER_Y), (-18.51, -OUTER_Y)]
INNER_HEX_CORNERS = [(-INNER_X, 0.0), (-17.46, INNER_Y), (17.46, INNER_Y), (INNER_X, 0.0), (17.46, -INNER_Y), (-17.46, -INNER_Y)]
frame = s3d.extrude("hexagonal_frame", s3d.poly(OUTER_HEX_CORNERS), WALL_HEIGHT)
s3d.cut(frame, s3d.extrude("inner_void", s3d.poly(INNER_HEX_CORNERS), WALL_HEIGHT))
a_frame = s3d.Frame((0, 0, BRACE_Z), normal=(110, 70, 0))
b_frame = s3d.Frame((0, 0, BRACE_Z), normal=(110, -70, 0))
brace_a = s3d.at(s3d.cylinder("cross_brace_a", BRACE_RADIUS * 2, BRACE_LENGTH), on=a_frame, z=-BRACE_LENGTH / 2)
brace_b = s3d.at(s3d.cylinder("cross_brace_b", BRACE_RADIUS * 2, BRACE_LENGTH), on=b_frame, z=-BRACE_LENGTH / 2)
s3d.join(frame, brace_a, brace_b)