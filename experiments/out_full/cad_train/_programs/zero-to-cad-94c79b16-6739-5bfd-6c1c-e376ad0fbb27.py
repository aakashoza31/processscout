import sand3d as s3d

OUTER_RADIUS = 30.0
HUB_LENGTH = 12.0
ARM_LENGTH = 20.0
ARM_WIDTH = 10.0
SLOT_WIDTH = 6.0
CHAMFER_SIZE = 0.8
HOLE_DIAMETER = 4.0
HOLE_OFFSET = 5.0
SLOT_LENGTH = 2 * (OUTER_RADIUS + ARM_LENGTH + ARM_WIDTH)
HOLE_CENTRE_RADIUS = OUTER_RADIUS + ARM_LENGTH - HOLE_OFFSET

body = s3d.cylinder("Part", 2 * OUTER_RADIUS, HUB_LENGTH)
arm = s3d.box("Arm", ARM_WIDTH, ARM_LENGTH, HUB_LENGTH)
arms = s3d.at(arm, on=s3d.ring(4, OUTER_RADIUS, start=90))
s3d.join(body, arms)
slot = s3d.box("Slot cutter", SLOT_WIDTH, SLOT_LENGTH, HUB_LENGTH)
slot = s3d.at(slot, z=-HUB_LENGTH / 2)
s3d.cut(body, slot)
s3d.chamfer(body, CHAMFER_SIZE, edges="side")