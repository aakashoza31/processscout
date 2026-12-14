import sand3d as s3d

BASE_LENGTH = 30
BASE_WIDTH = 10
BASE_THICKNESS = 3
OUTER_BAR_WIDTH = 3
INNER_BAR_WIDTH = 2
OUTER_BAR_HEIGHT = 43
INNER_BAR_HEIGHT = 44

base = s3d.box("base", BASE_LENGTH, BASE_WIDTH, BASE_THICKNESS)
left_outer = s3d.at(s3d.box("outer bar", OUTER_BAR_WIDTH, BASE_WIDTH, OUTER_BAR_HEIGHT), x=-7.5, z=BASE_THICKNESS)
left_inner = s3d.at(s3d.box("inner bar", INNER_BAR_WIDTH, BASE_WIDTH, INNER_BAR_HEIGHT), x=-5, z=BASE_THICKNESS)
right_inner = s3d.at(s3d.box("inner bar", INNER_BAR_WIDTH, BASE_WIDTH, INNER_BAR_HEIGHT), x=5, z=BASE_THICKNESS)
right_outer = s3d.at(s3d.box("outer bar", OUTER_BAR_WIDTH, BASE_WIDTH, OUTER_BAR_HEIGHT), x=7.5, z=BASE_THICKNESS)
s3d.join(base, left_outer, left_inner, right_inner, right_outer)
