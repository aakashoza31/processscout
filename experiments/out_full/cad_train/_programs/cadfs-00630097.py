import sand3d as s3d

LEFT_X = -25.81
PROFILE_WIDTH = 50.8
RIGHT_X = LEFT_X + PROFILE_WIDTH
PROFILE_CENTER_X = LEFT_X + PROFILE_WIDTH / 2
ARC_RADIUS = PROFILE_WIDTH / 2
TOP_Y = 30.02
STRAIGHT_HEIGHT = 50.8
BOTTOM_Y = TOP_Y - STRAIGHT_HEIGHT
DEPTH = 50.8
HALF_DEPTH = DEPTH / 2

profile = s3d.poly([
    (LEFT_X, BOTTOM_Y),
    (RIGHT_X, BOTTOM_Y),
    s3d.arc(center=(PROFILE_CENTER_X, TOP_Y), r=ARC_RADIUS, start=0, end=180),
])
part = s3d.extrude("ExtrudedDProfile", profile, DEPTH, both=True)
s3d.at(part, x=-(LEFT_X + RIGHT_X) / 2, y=-BOTTOM_Y, z=HALF_DEPTH)