import sand3d as s3d
LEFT_X = -838.2
RIGHT_X = 838.2
TOP_Y = 215.9
BOTTOM_Y = -1130.3
ARC_START_X = 101.6
ARC_START_Y = -215.9
ARC_MID_X = 368.63
ARC_MID_Y = -329.87
ARC_END_X = 482.6
ARC_END_Y = -596.9
STEP_X = 482.6
STEP_Y = -1130.3
THICKNESS = 12.7
OFFSET = 25.4
profile = s3d.poly([
    (LEFT_X, BOTTOM_Y + 457.2),
    (RIGHT_X, BOTTOM_Y + 457.2),
    (RIGHT_X, TOP_Y + 457.2),
    (LEFT_X, TOP_Y + 457.2),
    (LEFT_X, ARC_START_Y + 457.2),
    (ARC_START_X, ARC_START_Y + 457.2),
    s3d.arc(center=(101.6, -139.7), r=381, start=90, end=0),
    (ARC_END_X, ARC_END_Y + 457.2),
    (STEP_X, STEP_Y + 457.2),
])
plate = s3d.extrude("parametric_plate", profile, THICKNESS)
