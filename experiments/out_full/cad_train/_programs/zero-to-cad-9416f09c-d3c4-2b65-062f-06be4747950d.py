import sand3d as s3d

ARM_LENGTH = 80.0
ARM_HEIGHT = 20.0
ARM_WIDTH = 15.0
BASE_CHAMFER = 1.5
KEY_LENGTH = 30.0
SLOT_WIDTH = 5.0
SLOT_DEPTH = 7.0
HOLE_DIAMETER = 5.0
HOLE_SPACING = 30.0
RIB_WIDTH = 8.0
RIB_HEIGHT = 10.0
RIB_THICK = 5.0
FILLET_RADIUS = 1.0

base = s3d.box("Part", ARM_LENGTH, ARM_HEIGHT, ARM_WIDTH)
s3d.chamfer(base, BASE_CHAMFER, edges="bottom")
slot = s3d.extrude("keyway", s3d.rect(SLOT_DEPTH + BASE_CHAMFER + RIB_THICK, SLOT_WIDTH), KEY_LENGTH)
slot = s3d.at(slot, x=ARM_LENGTH / 2 - SLOT_DEPTH / 2, z=(ARM_WIDTH - KEY_LENGTH) / 2)
s3d.cut(base, slot)
rib = s3d.at(s3d.box("rib", RIB_WIDTH, RIB_HEIGHT, RIB_THICK), z=ARM_WIDTH)
s3d.fillet(rib, FILLET_RADIUS, edges="top")
s3d.join(base, rib)