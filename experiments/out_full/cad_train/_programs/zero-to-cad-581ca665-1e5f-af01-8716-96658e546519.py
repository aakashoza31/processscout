import sand3d as s3d

ARM_LENGTH = 80.0
ARM_WIDTH = 30.0
ARM_THICKNESS = 12.0
SLOT_LENGTH = 40.0
SLOT_WIDTH = 8.0
SLOT_OFFSET = 0.0
BOSS_DIAMETER = 12.0
FILLET_RADIUS = 2.0
CHAMFER_DISTANCE = 1.0
RIB_THICKNESS = 3.0
RIB_HEIGHT = 4.0
RIB_SPACING = 20.0
RIB_OFFSET_FROM_SIDE = 2.0

arm = s3d.extrude("Arm", s3d.rect(ARM_WIDTH, ARM_LENGTH, r=FILLET_RADIUS), ARM_THICKNESS)
s3d.cut(arm, s3d.at(s3d.extrude("Slot cutter", s3d.rect(SLOT_WIDTH, SLOT_LENGTH, chamfer=CHAMFER_DISTANCE), ARM_THICKNESS + 0.1), z=-0.05))
s3d.hole(arm, BOSS_DIAMETER, on=(0, 0))
rib_offset = ARM_WIDTH / 2 - RIB_THICKNESS - RIB_OFFSET_FROM_SIDE
rib = s3d.extrude("Rib", s3d.rect(RIB_THICKNESS, RIB_SPACING, chamfer=CHAMFER_DISTANCE), RIB_HEIGHT)
ribs = s3d.at(rib, x=rib_offset, z=ARM_THICKNESS)
ribs_other = s3d.at(s3d.copy(rib), x=-rib_offset, z=ARM_THICKNESS)
s3d.join(arm, ribs, ribs_other)