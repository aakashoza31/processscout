import sand3d as s3d

ARM_LENGTH = 40.0
ARM_WIDTH = 20.0
THICKNESS = 4.0
CENTRAL_CUTOUT_WIDTH = 12.0
CENTRAL_CUTOUT_HEIGHT = 12.0
HOLE_DIAMETER = 4.0
HOLE_SPACING = 12.0
EDGE_CHAMFER = 0.8
RIB_THICKNESS = 1.0
RIB_WIDTH = 6.0

TOTAL_CROSS_SPAN = ARM_WIDTH + 2 * ARM_LENGTH
RIB_LENGTH = TOTAL_CROSS_SPAN - ARM_WIDTH

cross = s3d.extrude("cross", s3d.rect(TOTAL_CROSS_SPAN, ARM_WIDTH), THICKNESS)
vertical = s3d.extrude("vertical bar", s3d.rect(ARM_WIDTH, TOTAL_CROSS_SPAN), THICKNESS)
s3d.join(cross, vertical)
s3d.pocket(cross, s3d.rect(CENTRAL_CUTOUT_WIDTH, CENTRAL_CUTOUT_HEIGHT), depth=THICKNESS)

horizontal_rib = s3d.at(s3d.extrude("horizontal rib", s3d.rect(RIB_LENGTH, RIB_WIDTH), RIB_THICKNESS), z=THICKNESS - RIB_THICKNESS)
vertical_rib = s3d.at(s3d.extrude("vertical rib", s3d.rect(RIB_WIDTH, RIB_LENGTH), RIB_THICKNESS), z=THICKNESS - RIB_THICKNESS)
s3d.join(cross, horizontal_rib, vertical_rib)

inner_holes = s3d.ring(4, CENTRAL_CUTOUT_WIDTH / 2 + HOLE_SPACING)
outer_holes = s3d.ring(4, CENTRAL_CUTOUT_WIDTH / 2 + 2 * HOLE_SPACING)
s3d.hole(cross, HOLE_DIAMETER, on=inner_holes)
s3d.hole(cross, HOLE_DIAMETER, on=outer_holes)
s3d.chamfer(cross, EDGE_CHAMFER, edges="top")