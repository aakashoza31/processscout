import sand3d as s3d

OUTER_WIDTH = 280.0
OUTER_DEPTH = 200.0
OUTER_HEIGHT = 400.0
INNER_WIDTH = 270.0
INNER_DEPTH = 190.0
INNER_DEPTH_HEIGHT = 300.0
BOTTOM_THICKNESS = OUTER_HEIGHT - INNER_DEPTH_HEIGHT
CORNER_RADIUS = 5.0
NOTCH_RADIUS = 30.0
NOTCH_X = -107.5
SLOPE_START_X = -135.0
SLOPE_END_X = 141.27
SLOPE_END_Z = 100.55
SIDE_CUT_DEPTH = 280.0

body = s3d.extrude("outer_body", s3d.rect(OUTER_WIDTH, OUTER_DEPTH, r=CORNER_RADIUS), OUTER_HEIGHT)
cavity = s3d.at(s3d.box("interior_cutter", INNER_WIDTH, INNER_DEPTH, INNER_DEPTH_HEIGHT), z=BOTTOM_THICKNESS)
s3d.cut(body, cavity)
s3d.hole(body, NOTCH_RADIUS * 2, on=s3d.Frame((NOTCH_X, 0, 0), normal=(1, 0, 0)))
slope_profile = s3d.poly([(SLOPE_START_X, 0), (SLOPE_END_X, 0), (SLOPE_END_X, SLOPE_END_Z)])
slope = s3d.extrude("slope_cutter", slope_profile, SIDE_CUT_DEPTH, on=s3d.Frame((0, OUTER_DEPTH / 2, 0), normal=(0, -1, 0), up=(0, 0, 1)))
s3d.cut(body, slope)