import sand3d as s3d

OUTER_RIGHT = 8875
OUTER_LEFT = -8625
OUTER_TOP = 7625
OUTER_BOTTOM = -5375
STEP_X = -4125
LOWER_RIGHT = 3875
UPPER_STEP_Y = 1625
LOWER_STEP_Y = -3875
THICKNESS = 200
OFFSET = 25
HOLE_LEFT = 3625
HOLE_RIGHT = 6125
HOLE_BOTTOM = -3375
HOLE_TOP = -175

plate = s3d.extrude("stepped_plate", s3d.poly([(8750, 6500), (-8750, 6500), (-8750, 500), (-4250, 500), (-4250, -6500), (3750, -6500), (3750, -5000), (8750, -5000)]), THICKNESS)
cutter = s3d.at(s3d.extrude("through_hole_cutter", s3d.rect(2500, 3200), THICKNESS * 2), x=4750, y=-2900, z=-100)
s3d.cut(plate, cutter)