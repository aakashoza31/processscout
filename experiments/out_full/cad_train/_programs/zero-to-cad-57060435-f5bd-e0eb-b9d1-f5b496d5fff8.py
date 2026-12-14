import sand3d as s3d

CROSS_SPAN = 80.0
ARM_WIDTH = 20.0
THICKNESS = 8.0
CENTRAL_HOLE_DIAMETER = 6.0
HOLE_SPACING = 15.0
RIB_WIDTH = 4.0
RIB_LENGTH = 12.0
RIB_HEIGHT = 6.0
RIB_SPACING = 25.0
RIB_ROWS = 2
RIB_COLS = 3

base_cross = s3d.extrude("base cross", s3d.rect(ARM_WIDTH, CROSS_SPAN), THICKNESS)
horizontal_arm = s3d.extrude("horizontal arm", s3d.rect(CROSS_SPAN, ARM_WIDTH), THICKNESS)
s3d.join(base_cross, horizontal_arm)
s3d.hole(base_cross, CENTRAL_HOLE_DIAMETER, on=s3d.grid(2, 2, HOLE_SPACING, HOLE_SPACING))
ribs = s3d.at(s3d.extrude("rib", s3d.rect(RIB_WIDTH, RIB_LENGTH), RIB_HEIGHT), on=s3d.grid(RIB_COLS, RIB_ROWS, RIB_SPACING, RIB_SPACING), z=THICKNESS)
s3d.join(base_cross, ribs)