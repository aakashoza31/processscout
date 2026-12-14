import sand3d as s3d

LEFT_X = -178.96
LEFT_STEP_X = -182.14
RIGHT_X = 125.84
RIGHT_STEP_X = 129.01
BOTTOM_Y = 6.54
STEP_Y0 = 31.94
STEP_Y1 = 57.34
STEP_Y2 = 82.74
TOP_Y = 108.14
RAISED_TOP_Y = 111.31
STEP_HEIGHT = STEP_Y0 - BOTTOM_Y
TOP_HEIGHT = RAISED_TOP_Y - TOP_Y
TOP_PITCH = 50.8
TOP_BAR_WIDTH = 25.4
HOLE_CENTER_X = 65.56
HOLE_CENTER_Y = 35.69
HOLE_RADIUS = 25.0
THICKNESS = 2 / 203.2

# Measured upper-edge profile, including the six bars at the stated pitch.
upper_edge = [
    (RIGHT_X, RAISED_TOP_Y), (-102.76, RAISED_TOP_Y),
    (-102.76, TOP_Y), (-127.36, TOP_Y),
    (-127.36, RAISED_TOP_Y), (-153.56, RAISED_TOP_Y),
    (-153.56, TOP_Y), (LEFT_X, TOP_Y),
]
outline = [
    (LEFT_X, BOTTOM_Y), (RIGHT_X, BOTTOM_Y), (RIGHT_STEP_X, BOTTOM_Y),
    (RIGHT_STEP_X, STEP_Y0), (RIGHT_X, STEP_Y0), (RIGHT_X, STEP_Y1),
    (RIGHT_STEP_X, STEP_Y1), (RIGHT_STEP_X, STEP_Y2), (RIGHT_X, STEP_Y2),
    (RIGHT_X, TOP_Y), (RIGHT_STEP_X, TOP_Y), (RIGHT_STEP_X, RAISED_TOP_Y),
] + upper_edge + [
    (LEFT_X, STEP_Y2), (LEFT_STEP_X, STEP_Y2), (LEFT_STEP_X, STEP_Y1),
    (LEFT_X, STEP_Y1), (LEFT_X, STEP_Y0), (LEFT_STEP_X, STEP_Y0),
    (LEFT_STEP_X, BOTTOM_Y),
]
plate = s3d.extrude("Plate", s3d.poly(outline), THICKNESS)
s3d.hole(plate, 2 * HOLE_RADIUS, on=(HOLE_CENTER_X, HOLE_CENTER_Y))
s3d.transform(plate, x=26.56, y=-58.92)