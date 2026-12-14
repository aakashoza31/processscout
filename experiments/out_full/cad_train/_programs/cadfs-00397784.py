import sand3d as s3d

OVERALL_HEIGHT = 63.5
OVERALL_DEPTH = 25.4
THICKNESS = 25.4
LIP_X = 12.7
INNER_X = 20.6375
INNER_Y = 9.53
RIGHT_X = 80.27
RIGHT_STEP_Y = 25.35
STEP_X = 67.48
STEP_TOP_Y = 50.8
INNER_RIGHT_X = 32.58
CORNER_RADIUS = 5.0
BEVEL_SEGMENTS = 8

profile = s3d.poly([
    (0, 0),
    (0, OVERALL_HEIGHT),
    (LIP_X, OVERALL_HEIGHT),
    (LIP_X, INNER_Y),
    (INNER_X, INNER_Y),
    (INNER_X, OVERALL_HEIGHT),
    (RIGHT_X, OVERALL_HEIGHT),
    (RIGHT_X, RIGHT_STEP_Y),
    (STEP_X, RIGHT_STEP_Y),
    (STEP_X, STEP_TOP_Y),
    (INNER_RIGHT_X, STEP_TOP_Y),
    (INNER_RIGHT_X, 0),
])
part = s3d.extrude("Extruded Profile", profile, THICKNESS, both=True)
s3d.fillet(part, CORNER_RADIUS, edges="side")