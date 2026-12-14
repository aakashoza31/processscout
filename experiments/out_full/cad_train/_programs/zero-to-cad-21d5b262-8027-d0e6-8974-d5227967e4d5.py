import sand3d as s3d
KNOB_OUTER_RADIUS = 30.0
KNOB_BASE_HEIGHT = 12.0
SHOULDER_HEIGHT = 8.0
SHOULDER_RADIUS = 38.0
RECESS_RADIUS = 20.0
RECESS_DEPTH = 5.0
PIVOT_HOLE_RADIUS = 4.0
CHAMFER_DISTANCE = 1.0
base = s3d.cylinder("base", 2 * SHOULDER_RADIUS, KNOB_BASE_HEIGHT)
upper = s3d.at(s3d.cylinder("upper", 2 * KNOB_OUTER_RADIUS, SHOULDER_HEIGHT), z=KNOB_BASE_HEIGHT)
result = s3d.join(base, upper)
s3d.hole(result, 2 * PIVOT_HOLE_RADIUS)
s3d.chamfer(result, CHAMFER_DISTANCE, edges="top")