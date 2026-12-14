import sand3d as s3d

ARM_LENGTH = 80.0
ARM_WIDTH = 30.0
ARM_THICKNESS = 8.0
SLOT_LENGTH = 50.0
SLOT_WIDTH = 6.0
SLOT_FILLET_RADIUS = 2.0
HOLE_DIAMETER = 5.0
HOLE_OFFSET = 12.0
RIB_HEIGHT = 2.0
RIB_WIDTH = 8.0
RIB_SPACING = 15.0

arm = s3d.box("arm", ARM_LENGTH, ARM_WIDTH, ARM_THICKNESS)
s3d.hole(arm, HOLE_DIAMETER, on=[(-ARM_LENGTH / 2 + HOLE_OFFSET, 0), (ARM_LENGTH / 2 - HOLE_OFFSET, 0)])
s3d.pocket(arm, s3d.rect(SLOT_LENGTH, SLOT_WIDTH, r=SLOT_FILLET_RADIUS), depth=ARM_THICKNESS)
rib_count = int((ARM_LENGTH - 2 * HOLE_OFFSET) // RIB_SPACING) + 1
rib_total_height = RIB_HEIGHT + ARM_THICKNESS / 100
rib_base_z = ARM_THICKNESS - ARM_THICKNESS / 100
rib_frames = s3d.grid(rib_count, 1, RIB_SPACING).move(x=-ARM_LENGTH / 2 + HOLE_OFFSET + (rib_count - 1) * RIB_SPACING / 2)
ribs = s3d.at(s3d.box("rib", RIB_WIDTH, ARM_WIDTH, rib_total_height), on=rib_frames, z=rib_base_z)
s3d.join(arm, ribs)