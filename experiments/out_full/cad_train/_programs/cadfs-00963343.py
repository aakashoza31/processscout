import sand3d as s3d

SIDE = 50.0
STEP_WIDTH = 5.0
BASE_THICKNESS = 5.0
RAISED_THICKNESS = 5.0
HOLE_X = -15.0
HOLE_Y = -10.0
HOLE_RADIUS = 4.0
COUNTERBORE_RADIUS = 5.0
COUNTERBORE_DEPTH = 2.5
PEG_RADIUS = 1.5
PEG_SPACING = 10.0
FEATURE_HEIGHT = 5.0
BAR_WIDTH = 10.0
BAR_DEPTH = 2.5
BAR_X = 15.0
BAR_Y_LOW = -13.75
BAR_Y_HIGH = -3.75
CONNECTOR_X = 8.75
CONNECTOR_Y = -8.75

part = s3d.box("part", SIDE, SIDE, BASE_THICKNESS)
raised = s3d.at(s3d.box("raised plate", SIDE, SIDE - STEP_WIDTH, RAISED_THICKNESS), y=STEP_WIDTH / 2, z=BASE_THICKNESS)
s3d.join(part, raised)
s3d.hole(part, 2 * HOLE_RADIUS, on=(HOLE_X, HOLE_Y), cbore=(2 * COUNTERBORE_RADIUS, COUNTERBORE_DEPTH))
pegs = s3d.at(s3d.cylinder("peg", 2 * PEG_RADIUS, FEATURE_HEIGHT), on=s3d.grid(2, 2, PEG_SPACING, PEG_SPACING), x=15.0, y=15.0, z=BASE_THICKNESS + RAISED_THICKNESS)
s3d.join(part, pegs)
# Fit-point outlines are the source sketch coordinates translated to the centred plate.
upper_points = [(-20.0, 20.0), (-15.0, 17.5), (-10.0, 20.0), (-5.0, 17.5), (0.0, 20.0)]
lower_points = [(-20.0, 15.0), (-15.0, 12.5), (-10.0, 15.0), (-5.0, 12.5), (0.0, 15.0)]
strip_profile = s3d.poly([s3d.spline(upper_points), s3d.spline(lower_points)])
strip = s3d.at(s3d.extrude("spline strip", strip_profile, FEATURE_HEIGHT), z=BASE_THICKNESS + RAISED_THICKNESS)
s3d.join(part, strip)
# Rounded-to-hundredth vertices of the translated triangular sketch, in mm.
triangle_points = [(-5.0, -5.0), (3.94, -0.53), (0.04, -7.73)]
triangle = s3d.at(s3d.extrude("triangle", s3d.poly(triangle_points), FEATURE_HEIGHT), z=BASE_THICKNESS + RAISED_THICKNESS)
s3d.join(part, triangle)
bar_a = s3d.at(s3d.box("bar", BAR_WIDTH, BAR_DEPTH, FEATURE_HEIGHT), x=BAR_X, y=BAR_Y_LOW, z=BASE_THICKNESS + RAISED_THICKNESS)
bar_b = s3d.at(s3d.box("bar", BAR_WIDTH, BAR_DEPTH, FEATURE_HEIGHT), x=BAR_X, y=BAR_Y_HIGH, z=BASE_THICKNESS + RAISED_THICKNESS)
connector = s3d.at(s3d.box("connector", BAR_DEPTH, 12.5, FEATURE_HEIGHT), x=CONNECTOR_X, y=CONNECTOR_Y, z=BASE_THICKNESS + RAISED_THICKNESS)
s3d.join(part, bar_a, bar_b, connector)