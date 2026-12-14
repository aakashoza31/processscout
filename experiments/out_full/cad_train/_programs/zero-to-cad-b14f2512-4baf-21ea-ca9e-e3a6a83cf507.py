import sand3d as s3d

PIVOT_RADIUS = 10.0
ARM_LENGTH = 60.0
ARM_THICKNESS = 12.0
SLOT_WIDTH = 8.0
SLOT_LENGTH = 40.0
SLOT_DEPTH = 6.0
COUNTERBORE_DIAMETER = 14.0
COUNTERBORE_DEPTH = 5.0
PILOT_DIAMETER = 6.0
CHAMFER_SIZE = 1.0

part = s3d.tube("Part", 2 * (PIVOT_RADIUS + ARM_LENGTH), 2 * PIVOT_RADIUS, ARM_THICKNESS)
slot_center_offset = PIVOT_RADIUS + ARM_LENGTH / 2
slot = s3d.extrude("slot cutter", s3d.rect(SLOT_WIDTH, SLOT_LENGTH, chamfer=CHAMFER_SIZE), SLOT_DEPTH + 2)
slot = s3d.at(slot, x=slot_center_offset, y=ARM_THICKNESS / 2, z=ARM_THICKNESS - SLOT_DEPTH)
s3d.cut(part, slot)