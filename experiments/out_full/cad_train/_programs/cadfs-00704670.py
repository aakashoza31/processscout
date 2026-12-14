import sand3d as s3d

HALF_CENTER_WIDTH = 35.25
HALF_CENTER_HEIGHT = 30.5
ARM_END_X = 70.25
ARM_HALF_HEIGHT = 15.5
STEM_HALF_WIDTH = 14.75
STEM_END_Y = 65.5
OPENING_OUTER_X = 28.25
OPENING_INNER_X = 14.75
OPENING_OUTER_Y = 23.5
OPENING_INNER_Y = 15.5
PLATE_OFFSET = 25.0
PLATE_THICKNESS = 5.0

body = s3d.extrude("Plate", s3d.rect(2 * HALF_CENTER_WIDTH, 2 * HALF_CENTER_HEIGHT), PLATE_THICKNESS)
arm = s3d.at(s3d.extrude("Arm", s3d.rect(ARM_END_X - HALF_CENTER_WIDTH, 2 * ARM_HALF_HEIGHT), PLATE_THICKNESS), x=(ARM_END_X + HALF_CENTER_WIDTH) / 2)
arm_other = s3d.transform(s3d.copy(arm), mirror="x")
stem = s3d.at(s3d.extrude("Stem", s3d.rect(2 * STEM_HALF_WIDTH, STEM_END_Y - HALF_CENTER_HEIGHT), PLATE_THICKNESS), y=(STEM_END_Y + HALF_CENTER_HEIGHT) / 2)
stem_other = s3d.transform(s3d.copy(stem), mirror="y")
s3d.join(body, arm, arm_other, stem, stem_other)
opening = s3d.extrude("Opening", s3d.rect(OPENING_OUTER_X - OPENING_INNER_X, OPENING_OUTER_Y - OPENING_INNER_Y), PLATE_THICKNESS + 2)
opening_x = (OPENING_OUTER_X + OPENING_INNER_X) / 2
opening_y = (OPENING_OUTER_Y + OPENING_INNER_Y) / 2
tools = s3d.at(opening, on=s3d.grid(2, 2, 2 * opening_x, 2 * opening_y), z=-1)
s3d.cut(body, tools)