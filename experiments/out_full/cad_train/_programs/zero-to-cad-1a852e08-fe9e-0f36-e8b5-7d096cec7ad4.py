import sand3d as s3d

OVERALL_LENGTH = 80
ARM_WIDTH = 20
THICKNESS = 12
HOLE_DIAMETER = 8
CHAMFER_DISTANCE = 1
KNURL_PITCH = 4
KNURL_HEIGHT = 1

hole_offset = OVERALL_LENGTH / 2 - ARM_WIDTH / 2 - 10
cross = s3d.extrude("cross_part", s3d.poly([(-OVERALL_LENGTH / 2, -ARM_WIDTH / 2), (-ARM_WIDTH / 2, -ARM_WIDTH / 2), (-ARM_WIDTH / 2, -OVERALL_LENGTH / 2), (ARM_WIDTH / 2, -OVERALL_LENGTH / 2), (ARM_WIDTH / 2, -ARM_WIDTH / 2), (OVERALL_LENGTH / 2, -ARM_WIDTH / 2), (OVERALL_LENGTH / 2, ARM_WIDTH / 2), (ARM_WIDTH / 2, ARM_WIDTH / 2), (ARM_WIDTH / 2, OVERALL_LENGTH / 2), (-ARM_WIDTH / 2, OVERALL_LENGTH / 2), (-ARM_WIDTH / 2, ARM_WIDTH / 2), (-OVERALL_LENGTH / 2, ARM_WIDTH / 2)]), THICKNESS)
s3d.hole(cross, HOLE_DIAMETER, on=[(0, 0), (hole_offset, 0), (-hole_offset, 0), (0, hole_offset), (0, -hole_offset)])
s3d.chamfer(cross, CHAMFER_DISTANCE)