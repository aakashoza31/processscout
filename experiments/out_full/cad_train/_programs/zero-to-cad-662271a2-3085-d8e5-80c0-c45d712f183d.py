import sand3d as s3d

ARM_LENGTH = 80.0
ARM_WIDTH = 20.0
ARM_THICKNESS = 6.0
SLOT_WIDTH = 6.0
SLOT_LENGTH = 30.0
WEB_LENGTH = 30.0
WEB_THICKNESS = 4.0
WEB_CHAMFER = 1.0
HOLE_DIAMETER = 4.0
BASE_PLATE_LENGTH = 30.0
BASE_PLATE_THICKNESS = 6.0
RIB_THICKNESS = 2.0
RIB_WIDTH = ARM_WIDTH - 2 * 2.0
RIB_LENGTH = 10.0
FILLET_RADIUS = 0.5

base = s3d.box("base", BASE_PLATE_LENGTH, ARM_WIDTH, BASE_PLATE_THICKNESS)
base = s3d.at(base, x=-47.5)
arm = s3d.box("arm", ARM_LENGTH, ARM_WIDTH, ARM_THICKNESS)
arm = s3d.at(arm, x=22.5)
s3d.join(base, arm)
slot = s3d.box("slot cutter", SLOT_WIDTH, SLOT_LENGTH, ARM_THICKNESS + 2 * FILLET_RADIUS)
slot = s3d.at(slot, x=22.5, z=-FILLET_RADIUS)
s3d.cut(base, slot)
s3d.hole(base, HOLE_DIAMETER, on=[(-32.5, ARM_WIDTH / 2), (22.5, ARM_WIDTH / 2)])
rib = s3d.box("rib", RIB_LENGTH, RIB_WIDTH, RIB_THICKNESS)
rib = s3d.at(rib, x=22.5)
s3d.join(base, rib)
s3d.chamfer(base, FILLET_RADIUS, angle=30.0)