import sand3d as s3d

OVERALL_LENGTH = 100.0
ARM_WIDTH = 15.0
ARM_THICKNESS = 10.0
CENTRAL_RIB_WIDTH = 20.0
CENTRAL_RIB_HEIGHT = 4.0
TRANSITION_RADIUS = 5.0
HOLE_DIAMETER = 6.0
HOLE_DEPTH = 5.0
CHAMFER_SIZE = 1.0
MARGIN_FROM_EDGE = 5.0

half_span = OVERALL_LENGTH / 2 - MARGIN_FROM_EDGE - HOLE_DIAMETER / 2
vertical = s3d.box("vertical bar", CENTRAL_RIB_WIDTH, OVERALL_LENGTH, ARM_THICKNESS)
horizontal = s3d.box("horizontal bar", OVERALL_LENGTH, CENTRAL_RIB_WIDTH, ARM_THICKNESS)
s3d.join(vertical, horizontal)
s3d.fillet(vertical, TRANSITION_RADIUS, edges="side")
rib = s3d.extrude("central rib", s3d.rect(CENTRAL_RIB_WIDTH, OVERALL_LENGTH / 2), CENTRAL_RIB_HEIGHT, on=vertical.face("top"))
s3d.chamfer(rib, CHAMFER_SIZE, edges="top")
s3d.join(vertical, rib)
s3d.hole(vertical, HOLE_DIAMETER, depth=HOLE_DEPTH, on=[(0, half_span), (0, -half_span), (half_span, 0), (-half_span, 0)])