import sand3d as s3d

BODY_WIDTH = 20.0
BODY_DEPTH = 20.0
BODY_HEIGHT = 20.0
FRONT_SLOT_WIDTH = 3.0
FRONT_SLOT_HEIGHT = 4.0
FRONT_SLOT_LOWER_Z = 2.0
UPPER_SLOT_WIDTH = 15.0
UPPER_SLOT_HEIGHT = 3.0
UPPER_SLOT_LOWER_Z = 13.78
SIDE_SLOT_WIDTH = 8.0
SIDE_SLOT_HEIGHT = 3.0
SIDE_SLOT_LOWER_Y = -7.45
SIDE_SLOT_LOWER_Z = 7.84

body = s3d.box("Body", BODY_WIDTH, BODY_DEPTH, BODY_HEIGHT)
front_cutter = s3d.extrude("front slot cutter", s3d.rect(FRONT_SLOT_WIDTH, BODY_DEPTH + 2.0), FRONT_SLOT_HEIGHT)
front_cutter = s3d.at(front_cutter, z=FRONT_SLOT_LOWER_Z)
front_tools = [s3d.at(s3d.copy(front_cutter), x=x) for x in (-5.98, 0.0194, 6.02)]
body = s3d.cut(body, *front_tools)
s3d.delete(front_cutter)
upper_cutter = s3d.extrude("upper slot cutter", s3d.rect(UPPER_SLOT_WIDTH, BODY_DEPTH + 2.0), UPPER_SLOT_HEIGHT)
upper_cutter = s3d.at(upper_cutter, x=0.0194, z=UPPER_SLOT_LOWER_Z)
body = s3d.cut(body, upper_cutter)
side_cutter = s3d.extrude("side slot cutter", s3d.rect(BODY_WIDTH + 2.0, SIDE_SLOT_WIDTH), SIDE_SLOT_HEIGHT)
side_cutter = s3d.at(side_cutter, x=0, y=SIDE_SLOT_LOWER_Y, z=SIDE_SLOT_LOWER_Z)
body = s3d.cut(body, side_cutter)