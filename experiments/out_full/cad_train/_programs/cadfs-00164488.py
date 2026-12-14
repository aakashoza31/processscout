import sand3d as s3d
import math

STRAIGHT_LENGTH = 80.0
END_RADIUS = 13.5
BODY_HEIGHT = 25.0
LEFT_TOP_HEIGHT = 3.0
RIGHT_TOP_HEIGHT = 25.0
TEXT_CUT_DEPTH = 2.0
EDGE_FILLET_RADIUS = 2.0
HALF_STRAIGHT = STRAIGHT_LENGTH / 2
OVERALL_HALF_LENGTH = HALF_STRAIGHT + END_RADIUS
SLOPE = (RIGHT_TOP_HEIGHT - LEFT_TOP_HEIGHT) / (2 * OVERALL_HALF_LENGTH)
ANGLE = math.degrees(math.atan(SLOPE))

outline = s3d.poly([
    s3d.arc(center=(HALF_STRAIGHT, 0), r=END_RADIUS, start=-90, end=90),
    s3d.arc(center=(-HALF_STRAIGHT, 0), r=END_RADIUS, start=90, end=270),
])
top_plane = s3d.Frame((0, 0, (LEFT_TOP_HEIGHT + RIGHT_TOP_HEIGHT) / 2), normal=(-SLOPE, 0, 1))
body = s3d.extrude("CapsuleRamp", outline, BODY_HEIGHT, until=top_plane)
s3d.soften(body, EDGE_FILLET_RADIUS, angle=35)
lettering = s3d.extrude("HODOR cutter", s3d.text("HODOR", 18), TEXT_CUT_DEPTH)
lettering = s3d.at(lettering, rx=0, ry=-ANGLE, z=(LEFT_TOP_HEIGHT + RIGHT_TOP_HEIGHT) / 2 - TEXT_CUT_DEPTH / 2 + 0.05)
s3d.cut(body, lettering)
