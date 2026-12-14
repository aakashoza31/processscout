import sand3d as s3d
import math

OUTER_DIAMETER = 40.0
CYLINDER_HEIGHT = 60.0
POCKET_WIDTH = 30.0
POCKET_DEPTH = 20.0
POCKET_ARC_HEIGHT = 5.0
POCKET_CUT_DEPTH = 15.0
CHAMFER_SIZE = 2.0

ARC_START_Y = POCKET_DEPTH / 2
ARC_CENTER_Y = ARC_START_Y - (POCKET_WIDTH / 2) ** 2 / (2 * POCKET_ARC_HEIGHT) + POCKET_ARC_HEIGHT / 2
ARC_RADIUS = math.sqrt((POCKET_WIDTH / 2) ** 2 + (ARC_START_Y - ARC_CENTER_Y) ** 2)
ARC_START_ANGLE = math.degrees(math.atan2(ARC_START_Y - ARC_CENTER_Y, POCKET_WIDTH / 2))
ARC_END_ANGLE = math.degrees(math.atan2(ARC_START_Y - ARC_CENTER_Y, -POCKET_WIDTH / 2))

body = s3d.cylinder("Part", OUTER_DIAMETER, CYLINDER_HEIGHT)
pocket_profile = s3d.poly([
    (-POCKET_WIDTH / 2, -POCKET_DEPTH / 2),
    (POCKET_WIDTH / 2, -POCKET_DEPTH / 2),
    (POCKET_WIDTH / 2, ARC_START_Y),
    s3d.arc(center=(0, ARC_CENTER_Y), r=ARC_RADIUS, start=ARC_START_ANGLE, end=ARC_END_ANGLE),
])
pocket = s3d.at(s3d.extrude("pocket cutter", pocket_profile, POCKET_CUT_DEPTH), on=body.face("top").offset(-POCKET_CUT_DEPTH))
s3d.cut(body, pocket)