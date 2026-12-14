import sand3d as s3d

WIDTH = 215.9
HEIGHT = 279.4
THICKNESS = 6.35
INNER_X = 82.55
TOP_INNER_Y = 114.3
BOTTOM_INNER_Y = -114.3
UPPER_APEX_Y = 12.7
LOWER_APEX_Y = -12.7
SIDE_TOP_Y = 63.5
SIDE_BOTTOM_Y = -63.5
SIDE_APEX_X = -19.05
SIDE_RIGHT_APEX_X = 19.05

plate = s3d.extrude("Plate", s3d.rect(WIDTH, HEIGHT), THICKNESS)
upper = s3d.extrude("upper opening", s3d.poly([(-INNER_X, TOP_INNER_Y), (0, UPPER_APEX_Y), (INNER_X, TOP_INNER_Y)]), THICKNESS)
lower = s3d.extrude("lower opening", s3d.poly([(-INNER_X, BOTTOM_INNER_Y), (INNER_X, BOTTOM_INNER_Y), (0, LOWER_APEX_Y)]), THICKNESS)
left = s3d.extrude("left opening", s3d.poly([(-INNER_X, SIDE_TOP_Y), (SIDE_APEX_X, 0), (-INNER_X, SIDE_BOTTOM_Y)]), THICKNESS)
right = s3d.extrude("right opening", s3d.poly([(INNER_X, SIDE_BOTTOM_Y), (SIDE_RIGHT_APEX_X, 0), (INNER_X, SIDE_TOP_Y)]), THICKNESS)
s3d.cut(plate, upper, lower, left, right)