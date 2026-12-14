import sand3d as s3d

OUTER_RADIUS = 20.0
SLOT_RADIUS = 5.0
BASE_DEPTH = 5.0
TOTAL_DEPTH = 25.0
STRAIGHT_LENGTH = 350.0

body = s3d.extrude("ParametricCapsuleBar", s3d.slot(STRAIGHT_LENGTH + 2 * OUTER_RADIUS, 2 * OUTER_RADIUS), TOTAL_DEPTH)
s3d.pocket(body, s3d.slot(STRAIGHT_LENGTH + 2 * SLOT_RADIUS, 2 * SLOT_RADIUS), depth=TOTAL_DEPTH - BASE_DEPTH, on=body.face("top"))