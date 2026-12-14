import sand3d as s3d

LEFT_X = -59.52
RIGHT_X = 0.0
TOP_Y = 43.01
DIAG_X = -13.78
LOWER_Y = 18.28
LOWER_LEFT_X = -48.92
ARC_MID_X = -29.76
ARC_MID_Y = 60.63
EXTRUSION_DEPTH = 89.662
OFFSET_DISTANCE = 25.4

HALF_CHORD = (RIGHT_X - LEFT_X) / 2
SAGITTA = ARC_MID_Y - TOP_Y
RADIUS = (HALF_CHORD * HALF_CHORD + SAGITTA * SAGITTA) / (2 * SAGITTA)
CENTER_Y = ARC_MID_Y - RADIUS
START_ANGLE = 180 - 180 * 0.0
END_ANGLE = 0
profile = s3d.poly([
    (RIGHT_X, TOP_Y),
    (DIAG_X, LOWER_Y),
    (LOWER_LEFT_X, LOWER_Y),
    (LEFT_X, TOP_Y),
    s3d.arc(center=(ARC_MID_X, CENTER_Y), r=RADIUS, start=150, end=30),
])
shape = s3d.extrude("ExtrudedSketch", profile, EXTRUSION_DEPTH)
s3d.at(shape, x=29.76, y=-39.45, z=0)