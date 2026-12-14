import sand3d as s3d
OVERALL_WIDTH = 60.0
OVERALL_HEIGHT = 60.0
ARM_WIDTH = 15.0
THICKNESS = 10.0
CLEARANCE_SLOT_WIDTH = 6.0
FILLET_RADIUS = 2.0
HOLE_DIAMETER = 6.0

half_height = OVERALL_HEIGHT / 2 - ARM_WIDTH / 2
half_width = OVERALL_WIDTH / 2 - ARM_WIDTH / 2
slot_length = OVERALL_WIDTH - 2 * ARM_WIDTH
cross = s3d.extrude("cross", s3d.poly([(-ARM_WIDTH / 2, -OVERALL_HEIGHT / 2), (ARM_WIDTH / 2, -OVERALL_HEIGHT / 2), (ARM_WIDTH / 2, -ARM_WIDTH / 2), (OVERALL_WIDTH / 2, -ARM_WIDTH / 2), (OVERALL_WIDTH / 2, ARM_WIDTH / 2), (ARM_WIDTH / 2, ARM_WIDTH / 2), (ARM_WIDTH / 2, OVERALL_HEIGHT / 2), (-ARM_WIDTH / 2, OVERALL_HEIGHT / 2), (-ARM_WIDTH / 2, ARM_WIDTH / 2), (-OVERALL_WIDTH / 2, ARM_WIDTH / 2), (-OVERALL_WIDTH / 2, -ARM_WIDTH / 2), (-ARM_WIDTH / 2, -ARM_WIDTH / 2)]), THICKNESS)
s3d.fillet(cross, FILLET_RADIUS, edges="side")
s3d.pocket(cross, s3d.rect(CLEARANCE_SLOT_WIDTH, slot_length), depth=THICKNESS)
s3d.hole(cross, HOLE_DIAMETER, on=[(0, half_height), (0, -half_height), (half_width, 0), (-half_width, 0)])