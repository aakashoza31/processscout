import sand3d as s3d

BODY_LENGTH = 60.0
BODY_WIDTH = 80.0
BODY_THICKNESS = 10.0
SLOT_LENGTH = 40.0
SLOT_WIDTH = 20.0
HOLE_DIAMETER = 5.0
HOLE_OFFSET_X = BODY_WIDTH / 2 - 10.0
HOLE_OFFSET_Y = BODY_LENGTH / 2 - 10.0
RIB_HEIGHT = 3.0
RIB_WIDTH = 30.0
JAW_LENGTH = 55.0
JAW_THICKNESS = 8.0
CHAMFER_DIST = 1.0

body = s3d.box("body", BODY_WIDTH, BODY_LENGTH, BODY_THICKNESS)
rib = s3d.at(s3d.box("rib", RIB_WIDTH, BODY_LENGTH, RIB_HEIGHT), z=-RIB_HEIGHT)
jaw_offset_x = BODY_WIDTH / 2 + JAW_THICKNESS / 2
jaws = s3d.at(s3d.box("jaws", JAW_THICKNESS, JAW_LENGTH, BODY_THICKNESS), x=-jaw_offset_x)
jaw_right = s3d.at(s3d.copy(jaws), x=jaw_offset_x)
s3d.join(body, rib, jaws, jaw_right)
s3d.pocket(body, s3d.rect(SLOT_WIDTH, SLOT_LENGTH), depth=BODY_THICKNESS + 2 * CHAMFER_DIST)
s3d.hole(body, HOLE_DIAMETER, on=s3d.grid(2, 2, 2 * HOLE_OFFSET_X, 2 * HOLE_OFFSET_Y))
s3d.chamfer(body, CHAMFER_DIST, angle=30)
