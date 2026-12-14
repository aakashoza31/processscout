import sand3d as s3d

OVERALL_LENGTH = 80.0
ARM_WIDTH = 20.0
ARM_LENGTH = (OVERALL_LENGTH - ARM_WIDTH) / 2.0
THICKNESS = 10.0
CENTRAL_CAVITY_WIDTH = 30.0
CENTRAL_CAVITY_HEIGHT = 30.0
CENTRAL_CAVITY_DEPTH = 4.0
HOLE_DIAMETER = 5.0
HOLE_SPACING = 15.0
HOLES_PER_ARM = 3
CHAMFER_DISTANCE = 2.0

cross = s3d.extrude("CrossPart", s3d.rect(OVERALL_LENGTH, ARM_WIDTH), THICKNESS)
vertical = s3d.extrude("VerticalArm", s3d.rect(ARM_WIDTH, OVERALL_LENGTH), THICKNESS)
s3d.join(cross, vertical)
s3d.chamfer(cross, CHAMFER_DISTANCE, edges="all", angle=30)
s3d.pocket(cross, s3d.rect(CENTRAL_CAVITY_WIDTH, CENTRAL_CAVITY_HEIGHT), depth=CENTRAL_CAVITY_DEPTH, on=cross.face("top"))
s3d.hole(cross, HOLE_DIAMETER, on=s3d.ring(4, HOLE_SPACING))
s3d.hole(cross, HOLE_DIAMETER, on=s3d.ring(4, 2 * HOLE_SPACING))