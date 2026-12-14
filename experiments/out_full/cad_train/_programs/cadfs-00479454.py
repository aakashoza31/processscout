import sand3d as s3d

CIRCLE_RADIUS = 8.0
EXTRUSION_DEPTH = 203.2
SHOULDER_X = 9.25
OUTER_X = 20.0
UPPER_Y = -13.3
STEP_Y = -20.0
BOTTOM_Y = -25.0
CIRCLE_LEFT_X = -4.0
CIRCLE_RIGHT_X = 4.0
CIRCLE_Y = -6.93
NECK_X = 7.68
NECK_LEFT_X = -7.68

profile = s3d.poly([
    (CIRCLE_LEFT_X, CIRCLE_Y),
    (NECK_LEFT_X, UPPER_Y),
    (-SHOULDER_X, UPPER_Y),
    (-SHOULDER_X, STEP_Y),
    (-OUTER_X, STEP_Y),
    (-OUTER_X, BOTTOM_Y),
    (0.0, BOTTOM_Y),
    (OUTER_X, BOTTOM_Y),
    (OUTER_X, STEP_Y),
    (SHOULDER_X, STEP_Y),
    (SHOULDER_X, UPPER_Y),
    (NECK_X, UPPER_Y),
    (CIRCLE_RIGHT_X, CIRCLE_Y),
    s3d.arc(center=(0, 0), r=CIRCLE_RADIUS, start=-60, end=300),
])
part = s3d.extrude("ExtrudedProfile", profile, EXTRUSION_DEPTH, both=True)
s3d.at(part, rx=90, y=EXTRUSION_DEPTH / 2, z=-BOTTOM_Y)