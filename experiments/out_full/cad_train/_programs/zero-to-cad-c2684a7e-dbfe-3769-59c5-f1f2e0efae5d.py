import sand3d as s3d

ARM_LENGTH = 80
ARM_WIDTH = 20
ARM_THICKNESS = 8
RIB_HEIGHT = 4
RIB_WIDTH = 5
RIB_OFFSET = 3
RIB_LENGTH = ARM_LENGTH - 2 * RIB_OFFSET
HOLE_DIAMETER = 4
HOLE_START = 15
HOLE_COUNT = 5
HOLE_SPACING = (ARM_LENGTH - 2 * HOLE_START) / (HOLE_COUNT - 1)
CHAMFER_DISTANCE = 0.8

base = s3d.box("Base", ARM_LENGTH, ARM_WIDTH, ARM_THICKNESS)
rib = s3d.extrude("Rib", s3d.rect(RIB_LENGTH, RIB_WIDTH, chamfer=CHAMFER_DISTANCE), RIB_HEIGHT)
left_rib_center = -ARM_WIDTH / 2 + RIB_OFFSET + RIB_WIDTH / 2
right_rib_center = ARM_WIDTH / 2 - RIB_OFFSET - RIB_WIDTH / 2
left_rib = s3d.at(s3d.copy(rib), x=left_rib_center, z=ARM_THICKNESS / 2)
right_rib = s3d.at(rib, x=right_rib_center, z=ARM_THICKNESS / 2)
s3d.join(base, left_rib, right_rib)
hole_array_center = -ARM_LENGTH / 2 + HOLE_START
s3d.hole(base, HOLE_DIAMETER, on=s3d.grid(HOLE_COUNT, 1, HOLE_SPACING).move(x=hole_array_center))