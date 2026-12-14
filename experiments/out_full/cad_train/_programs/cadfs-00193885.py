import sand3d as s3d

LENGTH = 80.0
WIDTH = 30.0
THICKNESS = 8.0
CORNER_RADIUS = 10.0
SLOT_OUTER_X = 40.0
SLOT_STEP_X = 18.75
SLOT_NECK_X = 12.12
SLOT_ARC_MID_X = 6.12
SLOT_HALF_WIDTH = 6.0
SHALLOW_CUT_DEPTH = 3.0
LARGE_HOLE_X = 24.75
LARGE_HOLE_RADIUS = 5.0
SMALL_HOLE_Y = 10.0
SMALL_HOLE_RADIUS = 1.7
BOOLEAN_EPSILON = 0.001

plate = s3d.extrude("Plate", s3d.rect(LENGTH, WIDTH, r=CORNER_RADIUS), THICKNESS)
plate = s3d.at(plate, z=-THICKNESS / 2)
left_slot_profile = s3d.poly([
    (-SLOT_OUTER_X, -WIDTH / 2),
    (-SLOT_STEP_X, -WIDTH / 2),
    (-SLOT_STEP_X, -SLOT_HALF_WIDTH),
    (-SLOT_NECK_X, -SLOT_HALF_WIDTH),
    s3d.arc(center=(-SLOT_ARC_MID_X, 0), r=SLOT_HALF_WIDTH, start=270, end=90),
    (-SLOT_STEP_X, SLOT_HALF_WIDTH),
    (-SLOT_STEP_X, WIDTH / 2),
    (-SLOT_OUTER_X, WIDTH / 2),
])
left_cut = s3d.extrude("Left shallow slot", left_slot_profile, SHALLOW_CUT_DEPTH + BOOLEAN_EPSILON)
left_cut = s3d.at(left_cut, z=THICKNESS / 2 - SHALLOW_CUT_DEPTH)
right_profile = s3d.mirror(left_slot_profile, flip="x")
right_cut = s3d.extrude("Right shallow slot", right_profile, SHALLOW_CUT_DEPTH + BOOLEAN_EPSILON)
right_cut = s3d.at(right_cut, z=THICKNESS / 2 - SHALLOW_CUT_DEPTH)
s3d.cut(plate, left_cut, right_cut)
s3d.hole(plate, 2 * LARGE_HOLE_RADIUS, on=s3d.grid(2, 1, 2 * LARGE_HOLE_X))
s3d.hole(plate, 2 * SMALL_HOLE_RADIUS, on=s3d.grid(2, 2, 2 * LARGE_HOLE_X, 2 * SMALL_HOLE_Y))