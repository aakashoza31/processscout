import sand3d as s3d

BODY_WIDTH = 114.3
BODY_HEIGHT = 88.9
BODY_DEPTH = 152.4
SLOT_WIDTH = 25.4
SLOT_DEPTH = 25.4
SLOT_START = 63.5
HOLE_DIAMETER = 25.4
HOLE_Z_LOW = 38.1
HOLE_Z_HIGH = 114.3
END_HOLE_DIAMETER = 12.7
END_HOLE_DEPTH = 38.1
FILLET_RADIUS = 38.1

body = s3d.box("Body", BODY_WIDTH, BODY_HEIGHT, BODY_DEPTH)
slot = s3d.box("Relief slot", SLOT_WIDTH, SLOT_DEPTH, BODY_DEPTH - SLOT_START)
slot = s3d.at(slot, y=-BODY_HEIGHT / 2 + SLOT_DEPTH / 2, z=SLOT_START + (BODY_DEPTH - SLOT_START) / 2)
slot_copies = s3d.at(slot, x=-BODY_WIDTH / 4), s3d.at(s3d.copy(slot), x=BODY_WIDTH / 4)
s3d.cut(body, *slot_copies)
s3d.hole(body, HOLE_DIAMETER, on=[s3d.Frame((0, 0, HOLE_Z_LOW), normal=(1, 0, 0)), s3d.Frame((0, 0, HOLE_Z_HIGH), normal=(1, 0, 0))])
s3d.hole(body, END_HOLE_DIAMETER, depth=END_HOLE_DEPTH, on=s3d.Frame((0, 0, 0), normal=(0, 0, 1)))