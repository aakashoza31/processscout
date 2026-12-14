import sand3d as s3d

HALF_WIDTH = 60.0
OUTER_HALF_WIDTH = 100.0
TOP_Y = 60.0
SHOULDER_Y = 15.0
BOTTOM_Y = -60.0
BASE_DEPTH = 3.0
RAISED_DEPTH = 10.0
HOLE_X = 52.5
HOLE_Y = 46.75
HOLE_RADIUS = 3.25
HOLE_DEPTH = 25.0

outline = s3d.poly([
    (-HALF_WIDTH, TOP_Y), (HALF_WIDTH, TOP_Y),
    s3d.spline([(HALF_WIDTH, TOP_Y), (OUTER_HALF_WIDTH, SHOULDER_Y)]),
    (OUTER_HALF_WIDTH, BOTTOM_Y), (-OUTER_HALF_WIDTH, BOTTOM_Y),
    (-OUTER_HALF_WIDTH, SHOULDER_Y),
    s3d.spline([(-OUTER_HALF_WIDTH, SHOULDER_Y), (-HALF_WIDTH, TOP_Y)])
])
plate = s3d.extrude("plate", outline, BASE_DEPTH)
s3d.hole(plate, 2 * HOLE_RADIUS, on=[(-HOLE_X, HOLE_Y), (HOLE_X, HOLE_Y)], depth=HOLE_DEPTH)
raised = s3d.at(s3d.box("raised", 2 * OUTER_HALF_WIDTH, 75.0, RAISED_DEPTH), y=-22.5, z=BASE_DEPTH)
s3d.join(plate, raised)
