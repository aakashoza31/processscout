import sand3d as s3d

CROSS_ARM_LENGTH = 40
CROSS_ARM_WIDTH = 20
CROSS_ARM_THICKNESS = 8
FILLET_RADIUS = 2
CENTRAL_RECESS_WIDTH = 30
CENTRAL_RECESS_LENGTH = 30
CENTRAL_RECESS_DEPTH = 6
HOLE_DIAMETER = 5
HOLE_DEPTH = 8
HOLE_OFFSET = 12
CHAMFER_SIZE = 1

arm_center_offset = CROSS_ARM_WIDTH / 2 + CROSS_ARM_LENGTH / 2
cross = s3d.extrude("center", s3d.rect(CROSS_ARM_WIDTH, CROSS_ARM_WIDTH), CROSS_ARM_THICKNESS)
vertical = s3d.at(s3d.extrude("vertical arms", s3d.rect(CROSS_ARM_WIDTH, CROSS_ARM_LENGTH), CROSS_ARM_THICKNESS), on=[s3d.Frame((0, arm_center_offset, 0)), s3d.Frame((0, -arm_center_offset, 0))])
horizontal = s3d.at(s3d.extrude("horizontal arms", s3d.rect(CROSS_ARM_LENGTH, CROSS_ARM_WIDTH), CROSS_ARM_THICKNESS), on=[s3d.Frame((arm_center_offset, 0, 0)), s3d.Frame((-arm_center_offset, 0, 0))])
s3d.join(cross, vertical, horizontal)
s3d.fillet(cross, FILLET_RADIUS, edges="side")
s3d.chamfer(cross, CHAMFER_SIZE, edges="top")
s3d.pocket(cross, s3d.rect(CENTRAL_RECESS_WIDTH, CENTRAL_RECESS_LENGTH), depth=CENTRAL_RECESS_DEPTH, on=cross.face("top"))