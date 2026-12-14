import sand3d as s3d

HUB_SIZE = 30.0
HUB_THICKNESS = 10.0
ARM_LENGTH = 40.0
ARM_THICKNESS = 8.0
FILLET_RADIUS = 2.0
CHAMFER_DIST = 1.0
HOLE_DIAMETER = 6.0
HOLE_OFFSET = HUB_SIZE / 2 - 10.0
SLOT_LENGTH = 20.0
SLOT_WIDTH = 6.0
RIB_HEIGHT = 3.0
RIB_THICKNESS = 3.0
RIB_SPACING = 12.0

hub = s3d.box("hub", HUB_SIZE, HUB_SIZE, HUB_THICKNESS)
s3d.hole(hub, HOLE_DIAMETER, on=[(-HOLE_OFFSET, -HOLE_OFFSET), (HOLE_OFFSET, -HOLE_OFFSET), (HOLE_OFFSET, HOLE_OFFSET), (-HOLE_OFFSET, HOLE_OFFSET)])
arm_outer_radius = HUB_SIZE / 2 + ARM_LENGTH
arm = s3d.at(s3d.tube("annular arm", arm_outer_radius * 2, HUB_SIZE, ARM_THICKNESS), z=HUB_THICKNESS / 2)
rib = s3d.at(s3d.box("rib", RIB_SPACING, RIB_THICKNESS, RIB_HEIGHT), x=HUB_SIZE / 2 + ARM_LENGTH / 2, z=HUB_THICKNESS / 2 + (ARM_THICKNESS - RIB_HEIGHT) / 2)
s3d.join(arm, rib)
s3d.join(hub, arm)
slots = s3d.box("clearance slot tool", SLOT_LENGTH, SLOT_WIDTH, ARM_THICKNESS + 2)
s3d.cut(hub, s3d.at(slots, on=s3d.ring(4, HUB_SIZE / 2 + ARM_LENGTH / 2)))