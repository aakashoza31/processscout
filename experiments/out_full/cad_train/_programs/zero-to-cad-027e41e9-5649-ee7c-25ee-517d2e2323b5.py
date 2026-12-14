import sand3d as s3d

OUTER_WIDTH = 80.0
OUTER_HEIGHT = 30.0
THICKNESS = 20.0
POCKET_WIDTH = 40.0
POCKET_HEIGHT = 15.0
POCKET_DEPTH = 10.0
EDGE_CHAMFER = 1.0
HOLE_DIAMETER = 4.0
COUNTERSINK_DIAMETER = 8.0
COUNTERSINK_ANGLE = 90
HOLE_SPACING = 20.0

body = s3d.extrude("SupportSleeve", s3d.rect(OUTER_WIDTH, OUTER_HEIGHT, chamfer=EDGE_CHAMFER), THICKNESS)
pocket_profile = s3d.rect(POCKET_WIDTH, POCKET_HEIGHT, chamfer=EDGE_CHAMFER)
pocket = s3d.at(s3d.extrude("PocketCutter", pocket_profile, POCKET_DEPTH + EDGE_CHAMFER), z=THICKNESS - POCKET_DEPTH)
s3d.cut(body, pocket)
s3d.hole(body, HOLE_DIAMETER, on=s3d.Frame((0, 0, THICKNESS)))