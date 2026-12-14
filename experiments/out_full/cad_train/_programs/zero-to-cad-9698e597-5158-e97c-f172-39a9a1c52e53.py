import sand3d as s3d

HUB_RADIUS = 15.0
HUB_THICKNESS = 10.0
FLANGE_OUTER_RADIUS = 30.0
FLANGE_THICKNESS = 5.0
ARM_LENGTH = 40.0
ARM_WIDTH = 12.0
RIB_HEIGHT = 8.0
RIB_WIDTH = 4.0
SLOT_WIDTH = 4.0
SLOT_LENGTH = 30.0
HOLE_DIAMETER = 4.0
COUNTERSINK_DIAMETER = 7.0
HOLE_OFFSET = 20.0
CHAMFER_SIZE = 1.0

hub = s3d.cylinder("hub", 2 * HUB_RADIUS, HUB_THICKNESS)
flange = s3d.tube("flange", 2 * FLANGE_OUTER_RADIUS, 2 * HUB_RADIUS, FLANGE_THICKNESS)
s3d.join(hub, s3d.at(flange, z=0))
arm = s3d.box("arm", ARM_LENGTH, ARM_WIDTH, HUB_THICKNESS)
other_arm = s3d.at(s3d.copy(arm), rz=90)
s3d.join(hub, arm, other_arm)
rib = s3d.box("rib", RIB_HEIGHT, RIB_WIDTH, HUB_THICKNESS)
s3d.join(hub, rib)
slots = s3d.box("slot cutter", SLOT_LENGTH, SLOT_WIDTH, HUB_THICKNESS + 2 * FLANGE_THICKNESS)
s3d.cut(hub, s3d.at(slots, x=0, y=ARM_LENGTH / 2, z=-FLANGE_THICKNESS), s3d.at(s3d.copy(slots), x=0, y=-ARM_LENGTH / 2, z=-FLANGE_THICKNESS), s3d.at(s3d.copy(slots), x=ARM_LENGTH / 2, y=0, z=-FLANGE_THICKNESS), s3d.at(s3d.copy(slots), x=-ARM_LENGTH / 2, y=0, z=-FLANGE_THICKNESS))
s3d.hole(hub, HOLE_DIAMETER, on=s3d.ring(4, HOLE_OFFSET, start=0), depth=HUB_THICKNESS, csk=(COUNTERSINK_DIAMETER, 90))
s3d.chamfer(hub, CHAMFER_SIZE, angle=30)