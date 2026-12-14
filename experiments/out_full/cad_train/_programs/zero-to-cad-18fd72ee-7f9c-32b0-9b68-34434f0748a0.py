import sand3d as s3d

OVERALL_THICKNESS = 12.0
CENTER_WIDTH = 30.0
ARM_WIDTH = 12.0
ARM_LENGTH = 40.0
POCKET_WIDTH = 10.0
POCKET_LENGTH = 20.0
POCKET_DEPTH = 8.0
FILLET_RADIUS = 1.0
HOLE_DIAMETER = 6.0
HOLE_OFFSET = CENTER_WIDTH / 2 + ARM_LENGTH / 2
OVERLAP = ARM_WIDTH / 2
OFFSET = CENTER_WIDTH / 2 + ARM_LENGTH / 2 - OVERLAP

cross = s3d.extrude("cross", s3d.rect(CENTER_WIDTH, CENTER_WIDTH), OVERALL_THICKNESS)
arm_x = s3d.at(s3d.box("arm x", ARM_LENGTH, ARM_WIDTH, OVERALL_THICKNESS), x=OFFSET)
arm_y = s3d.at(s3d.box("arm y", ARM_WIDTH, ARM_LENGTH, OVERALL_THICKNESS), y=OFFSET)
arm_x_other = s3d.transform(s3d.copy(arm_x), mirror="x")
arm_y_other = s3d.transform(s3d.copy(arm_y), mirror="y")
s3d.join(cross, arm_x, arm_x_other, arm_y, arm_y_other)
s3d.pocket(cross, s3d.rect(POCKET_WIDTH, POCKET_LENGTH), depth=POCKET_DEPTH, on=cross.face("top"))
s3d.hole(cross, HOLE_DIAMETER, on=s3d.ring(4, HOLE_OFFSET, start=0))
s3d.fillet(cross, FILLET_RADIUS, edges="top")
s3d.fillet(cross, FILLET_RADIUS, edges="bottom")