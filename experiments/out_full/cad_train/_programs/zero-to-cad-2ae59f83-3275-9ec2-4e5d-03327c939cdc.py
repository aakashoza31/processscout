import sand3d as s3d

OUTER_DIAMETER = 30.0
THICKNESS = 4.0
SLOT_WIDTH = 5.0
SLOT_LENGTH = 20.0
RIB_WIDTH = 8.0
RIB_HEIGHT = 2.0
RIB_DEPTH = 1.0
TAP_HOLE_DIAMETER = 2.6
CHAMFER_SIZE = 0.5

body = s3d.cylinder("body", OUTER_DIAMETER, THICKNESS)
rib = s3d.at(s3d.box("rib", RIB_WIDTH, RIB_HEIGHT, RIB_DEPTH), z=THICKNESS)
s3d.join(body, rib)
slot = s3d.at(s3d.extrude("slot", s3d.rect(SLOT_LENGTH, SLOT_WIDTH), THICKNESS + RIB_DEPTH + 2 * CHAMFER_SIZE), z=-CHAMFER_SIZE)
s3d.cut(body, slot)