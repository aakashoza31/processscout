import sand3d as s3d

CROSS_SPAN = 80.0
ARM_WIDTH = 20.0
THICKNESS = 12.0
FILLET_RADIUS = 2.0
CHAMFER_SIZE = 0.5
POCKET_WIDTH = 30.0
POCKET_HEIGHT = 30.0
POCKET_DEPTH = 6.0
HOLE_DIAMETER = 5.0
HOLE_OFFSET = CROSS_SPAN / 2 - 10.0

horizontal = s3d.extrude("horizontal arm", s3d.rect(CROSS_SPAN, ARM_WIDTH), THICKNESS)
vertical = s3d.extrude("vertical arm", s3d.rect(ARM_WIDTH, CROSS_SPAN), THICKNESS)
cross = s3d.join(horizontal, vertical)
s3d.fillet(cross, FILLET_RADIUS, edges="side")
s3d.chamfer(cross, CHAMFER_SIZE, edges="top")
s3d.pocket(cross, s3d.rect(POCKET_WIDTH, POCKET_HEIGHT), depth=POCKET_DEPTH)
s3d.hole(cross, HOLE_DIAMETER, on=[(-HOLE_OFFSET, 0), (HOLE_OFFSET, 0), (0, -HOLE_OFFSET), (0, HOLE_OFFSET)])