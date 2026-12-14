import sand3d as s3d

BODY_HALF_WIDTH = 50.0
BODY_LENGTH = 260.0
BODY_TOP = 23.0
BODY_BOTTOM = 0.0
STEP_X = 45.0
STEP_BOTTOM = -5.0
M8_CLEARANCE_DIAMETER = 6.8
M10_CLEARANCE_DIAMETER = 8.8
COUNTERBORE_DIAMETER = 19.0
COUNTERBORE_INNER_DIAMETER = 11.0
COUNTERBORE_DEPTH = 13.0

body = s3d.extrude("Parametric body", s3d.poly([(-BODY_HALF_WIDTH, BODY_BOTTOM), (STEP_X, BODY_BOTTOM), (STEP_X, STEP_BOTTOM), (BODY_HALF_WIDTH, STEP_BOTTOM), (BODY_HALF_WIDTH, BODY_TOP), (-BODY_HALF_WIDTH, BODY_TOP)]), BODY_LENGTH, both=True)

m8 = s3d.grid(2, 1, 38.0).move(y=0)
m8_frames = [s3d.Frame((x, 0, z), normal=(0, 1, 0), up=(0, 0, 1)) for z in (-115.0, -45.0, -5.0) for x in (-19.0, 19.0)]
s3d.hole(body, M8_CLEARANCE_DIAMETER, on=m8_frames)
m10_frames = [s3d.Frame((x, 0, z), normal=(0, 1, 0), up=(0, 0, 1)) for z in (35.0, 90.0) for x in (-41.0, 41.0)]
s3d.hole(body, M10_CLEARANCE_DIAMETER, on=m10_frames)
cb_frames = [s3d.Frame((x, 0, z), normal=(0, 1, 0), up=(0, 0, 1)) for z in (-109.0, -57.0) for x in (-36.0, 36.0)]
s3d.hole(body, COUNTERBORE_INNER_DIAMETER, on=cb_frames)
# Counterbores enter from the front (+Y) face.
cbore_frames = [s3d.Frame((x, BODY_TOP, z), normal=(0, -1, 0), up=(0, 0, 1)) for z in (-109.0, -57.0) for x in (-36.0, 36.0)]
s3d.hole(body, COUNTERBORE_DIAMETER, depth=COUNTERBORE_DEPTH, on=cbore_frames)