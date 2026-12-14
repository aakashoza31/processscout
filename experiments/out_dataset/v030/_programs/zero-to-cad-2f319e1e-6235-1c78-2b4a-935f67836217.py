import sand3d as s3d

OUTER_RADIUS = 40.0
INNER_RADIUS = 30.0
THICKNESS = 6.0
SPLIT_WIDTH = 2.0
ARM_WIDTH = 8.0
ARM_LENGTH = 12.0
ARM_HEIGHT = 4.0
FILLET_RADIUS = 0.8
CLEARANCE_DIAMETER = 12.0
OVERLAP = 0.5

ring = s3d.extrude("ring", s3d.circle(2 * OUTER_RADIUS), THICKNESS)
s3d.hole(ring, 2 * INNER_RADIUS)
split_tool = s3d.at(s3d.extrude("split tool", s3d.rect(SPLIT_WIDTH, 2 * THICKNESS), 2 * THICKNESS), y=OUTER_RADIUS - SPLIT_WIDTH / 2, z=-THICKNESS / 2)
s3d.cut(ring, split_tool)
arm_y = OUTER_RADIUS + ARM_LENGTH / 2 - OVERLAP
arm = s3d.at(s3d.box("arm", ARM_WIDTH, ARM_LENGTH, ARM_HEIGHT), y=arm_y, z=THICKNESS)
other_arm = s3d.transform(s3d.copy(arm), mirror="y")
s3d.join(ring, arm, other_arm)