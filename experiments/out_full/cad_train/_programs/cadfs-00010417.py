import sand3d as s3d
BASE_RADIUS = 45.0
BASE_THICKNESS = 10.0
BASE_BOTTOM_CHAMFER = 3.0
STEM_RADIUS = 7.5
STEM_HEIGHT = 120.0
STEM_TOP_CHAMFER = 5.0
BOTTOM_RECESS_OUTER_RADIUS = 37.5
BOTTOM_RECESS_INNER_RADIUS = 26.0
BOTTOM_RECESS_DEPTH = 5.0
COUNTERBORE_RADIUS = 11.0
COUNTERBORE_DEPTH = 6.0
INNER_RECESS_RADIUS = 6.25
INNER_RECESS_DEPTH = 1.0
base_main_height = BASE_THICKNESS - BASE_BOTTOM_CHAMFER
base = s3d.at(s3d.cylinder("base", BASE_RADIUS * 2, base_main_height), z=BASE_BOTTOM_CHAMFER)
bevel = s3d.cone("lower bevel", (BASE_RADIUS - BASE_BOTTOM_CHAMFER) * 2, BASE_BOTTOM_CHAMFER, d2=BASE_RADIUS * 2)
s3d.join(base, bevel)
groove_tool = s3d.tube("groove", BOTTOM_RECESS_OUTER_RADIUS * 2, BOTTOM_RECESS_INNER_RADIUS * 2, BOTTOM_RECESS_DEPTH)
s3d.cut(base, groove_tool)
s3d.hole(base, COUNTERBORE_RADIUS * 2, depth=COUNTERBORE_DEPTH)
s3d.hole(base, INNER_RECESS_RADIUS * 2, depth=INNER_RECESS_DEPTH, on=s3d.Frame((0, 0, COUNTERBORE_DEPTH)))
stem_straight_height = STEM_HEIGHT - STEM_TOP_CHAMFER
stem = s3d.at(s3d.cylinder("stem", STEM_RADIUS * 2, stem_straight_height), z=BASE_THICKNESS)
tip = s3d.at(s3d.cone("tip", STEM_RADIUS * 2, STEM_TOP_CHAMFER, d2=(STEM_RADIUS - STEM_TOP_CHAMFER) * 2), z=BASE_THICKNESS + stem_straight_height)
s3d.join(base, stem, tip)