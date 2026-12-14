import sand3d as s3d

TOTAL_LENGTH = 80.0
ARM_WIDTH = 30.0
THICKNESS = 10.0
SLOT_WIDTH = 15.0
SLOT_LENGTH = 60.0
HOLE_DIAMETER = 5.5
HOLE_END_MARGIN = 10.0
CHAMFER_DISTANCE = 2.0
RIB_THICKNESS = 5.0
RIB_HEIGHT = 5.0

cross = s3d.extrude("cross", s3d.rect(TOTAL_LENGTH, ARM_WIDTH), THICKNESS)
vertical_arm = s3d.extrude("vertical arm", s3d.rect(ARM_WIDTH, TOTAL_LENGTH), THICKNESS)
s3d.join(cross, vertical_arm)
s3d.pocket(cross, s3d.rect(SLOT_WIDTH, SLOT_LENGTH), depth=THICKNESS)
s3d.hole(cross, HOLE_DIAMETER, on=s3d.ring(2, TOTAL_LENGTH / 2 - HOLE_END_MARGIN, angle=180).turn(rz=90))
s3d.hole(cross, HOLE_DIAMETER, on=s3d.ring(2, TOTAL_LENGTH / 2 - HOLE_END_MARGIN, start=90, angle=180).turn(rz=90))
s3d.chamfer(cross, CHAMFER_DISTANCE, edges="side")