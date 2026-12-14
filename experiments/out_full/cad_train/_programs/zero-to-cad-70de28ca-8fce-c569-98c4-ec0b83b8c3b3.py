import sand3d as s3d

WIDTH = 80
HEIGHT = 40
BASE_THICKNESS = 10
KNOB_RADIUS = 12
KNOB_HEIGHT = 8
WALL_THICKNESS = 0.6
HOLE_DIAMETER = 3
HOLE_OFFSET_X = 25
HOLE_OFFSET_Y = 12
CHAMFER_DISTANCE = 0.8
DOVETAIL_HEIGHT = 30
DOVETAIL_BOTTOM_WIDTH = 6
DOVETAIL_TOP_WIDTH = 10
CUT_DEPTH = 5

base = s3d.box("Part", WIDTH, HEIGHT, BASE_THICKNESS)
s3d.chamfer(base, CHAMFER_DISTANCE, edges="top bottom")
s3d.hole(base, HOLE_DIAMETER, on=s3d.grid(2, 2, 2 * HOLE_OFFSET_X, 2 * HOLE_OFFSET_Y))
knob = s3d.cylinder("knob", 2 * KNOB_RADIUS, KNOB_HEIGHT)
knob = s3d.at(knob, z=BASE_THICKNESS)
s3d.join(base, knob)
groove_profile = s3d.poly([
    (-DOVETAIL_HEIGHT / 2, BASE_THICKNESS / 2 - DOVETAIL_BOTTOM_WIDTH / 2),
    (-DOVETAIL_HEIGHT / 2, BASE_THICKNESS / 2 + DOVETAIL_BOTTOM_WIDTH / 2),
    (DOVETAIL_HEIGHT / 2, BASE_THICKNESS / 2 + DOVETAIL_TOP_WIDTH / 2),
    (DOVETAIL_HEIGHT / 2, BASE_THICKNESS / 2 - DOVETAIL_TOP_WIDTH / 2),
])
groove = s3d.extrude("dovetail cutter", groove_profile, CUT_DEPTH + 1)
groove = s3d.at(groove, x=WIDTH / 2 - CUT_DEPTH)
s3d.cut(base, groove)