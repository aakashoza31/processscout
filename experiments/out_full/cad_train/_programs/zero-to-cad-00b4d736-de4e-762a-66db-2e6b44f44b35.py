import sand3d as s3d
import math

BRACKET_WIDTH = 80.0
BRACKET_HEIGHT = 60.0
THICKNESS = 8.0
BRACE_WIDTH = 12.0
CHAMFER_DISTANCE = 0.8
HOLE_DIAMETER = 5.0
CSK_ANGLE = 82.0
BLIND_DEPTH = 4.0
HOLE_COUNT = 5

spacing = (BRACKET_WIDTH - BRACE_WIDTH - 20) / (HOLE_COUNT - 1)
profile = s3d.poly([(0, 0), (BRACKET_WIDTH, 0), (BRACKET_WIDTH, BRACKET_HEIGHT), (BRACE_WIDTH, BRACKET_HEIGHT), (0, BRACKET_HEIGHT / 2)])
bracket = s3d.extrude("bracket", profile, THICKNESS)
s3d.chamfer(bracket, CHAMFER_DISTANCE)
# Polygon centroid is (34.29, 25.71); array is centred on that centroid.
centroid_x = 34.29
centroid_y = 25.71
frames = s3d.grid(HOLE_COUNT, 1, spacing, 0).move(x=centroid_x, y=centroid_y)
s3d.hole(bracket, HOLE_DIAMETER, depth=BLIND_DEPTH, csk=(HOLE_DIAMETER * 2, CSK_ANGLE), on=frames)
