import sand3d as s3d

TOP_Y = 179.61
LEFT_TOP_X = -121.07
UPPER_RIGHT_X = 113.93
RIGHT_X = 179.61
RIGHT_STEP_Y = 114.02
RIGHT_LOWER_Y = -120.62
LOWER_RIGHT_X = 54.74
LOWER_RIGHT_Y = -169.74
LOWER_LEFT_X = -166.03
LOWER_LEFT_Y = 64.44
HOLE_X = -3.39
HOLE_Y = -3.39
HOLE_RADIUS = 137.72
THICKNESS = 12.7

# Measured start, midpoint and end coordinates for the outer circular arc, in mm.
ARC_GUIDE_POINTS = [
    (54.74, -169.74),
    (-131.61, -124.27),
    (-166.03, 64.44),
]

profile = s3d.poly([
    (LEFT_TOP_X, TOP_Y),
    (UPPER_RIGHT_X, TOP_Y),
    (RIGHT_X, RIGHT_STEP_Y),
    (RIGHT_X, RIGHT_LOWER_Y),
    (LOWER_RIGHT_X, LOWER_RIGHT_Y),
    s3d.arc(through=ARC_GUIDE_POINTS[1], to=ARC_GUIDE_POINTS[2]),
    (LOWER_LEFT_X, LOWER_LEFT_Y),
])
plate = s3d.extrude("Profile", profile, THICKNESS)
s3d.hole(plate, 2 * HOLE_RADIUS, on=(HOLE_X, HOLE_Y))