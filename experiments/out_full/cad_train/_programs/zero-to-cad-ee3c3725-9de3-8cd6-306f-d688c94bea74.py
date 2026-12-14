import sand3d as s3d

BODY_LENGTH = 70.0
BODY_DIAMETER = 30.0
SHOULDER_LENGTH = 12.0
SHOULDER_DIAMETER = 40.0
OVERLAP = 2.0
SET_SCREW_DIAMETER = 5.0
SET_SCREW_HEAD_DIAMETER = 10.0
SET_SCREW_HEAD_DEPTH = 4.0
SET_SCREW_OFFSET_X = BODY_DIAMETER * 0.25
KEYWAY_OFFSET_X = -BODY_DIAMETER * 0.25
KEYWAY_WIDTH = 4.0
KEYWAY_DEPTH = 5.0
RELIEF_DIAMETER = 6.0
RELIEF_DEPTH = 8.0
RELIEF_COUNT = 6

body = s3d.cylinder("body", BODY_DIAMETER, BODY_LENGTH)
shoulder = s3d.at(s3d.cylinder("shoulder", SHOULDER_DIAMETER, SHOULDER_LENGTH), z=(BODY_LENGTH - SHOULDER_LENGTH) / 2)
s3d.join(body, shoulder)
# Recess the large counterbore and its smaller through-going axial screw bore from the upper end.
s3d.hole(body, SET_SCREW_HEAD_DIAMETER, depth=SET_SCREW_HEAD_DEPTH, on=(SET_SCREW_OFFSET_X, 0, BODY_LENGTH))
s3d.hole(body, SET_SCREW_DIAMETER, depth=BODY_LENGTH + 2 * SHOULDER_LENGTH, on=(SET_SCREW_OFFSET_X, 0, BODY_LENGTH))
# The square-ended keyway is a rectangular pocket in the same end face.
s3d.pocket(body, s3d.rect(KEYWAY_WIDTH, BODY_DIAMETER), depth=KEYWAY_DEPTH, on=s3d.Frame((KEYWAY_OFFSET_X, 0, BODY_LENGTH)))
# Relief bores enter from both axial faces of the flange.
relief_tool = s3d.cylinder("relief tool", RELIEF_DIAMETER, RELIEF_DEPTH)
relief_on = s3d.ring(RELIEF_COUNT, SHOULDER_DIAMETER / 2 - RELIEF_DEPTH / 2)
upper_reliefs = s3d.at(s3d.copy(relief_tool), on=relief_on, z=(BODY_LENGTH + SHOULDER_LENGTH) / 2 - RELIEF_DEPTH)
lower_reliefs = s3d.at(relief_tool, on=relief_on, z=(BODY_LENGTH - SHOULDER_LENGTH) / 2)
s3d.cut(body, upper_reliefs, lower_reliefs)