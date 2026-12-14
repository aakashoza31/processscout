import sand3d as s3d

HALF_WIDTH = 55
HALF_HEIGHT = 30
THICKNESS = 3.5
OFFSET = 25
LEFT_TOP_X = 45
LEFT_TOP_Y = 20
LEFT_BOTTOM_X = 43
LEFT_BOTTOM_Y = 18
RIGHT_TOP_X = 45
RIGHT_BOTTOM_X = 45
CORNER_RADIUS = 10
LEFT_BOTTOM_RADIUS = 12

profile = s3d.poly([
    (HALF_WIDTH, HALF_HEIGHT),
    (-LEFT_TOP_X, HALF_HEIGHT),
    s3d.arc(center=(-LEFT_TOP_X, LEFT_TOP_Y), r=CORNER_RADIUS, start=90, end=180),
    (-HALF_WIDTH, -LEFT_BOTTOM_Y),
    s3d.arc(center=(-LEFT_BOTTOM_X, -LEFT_BOTTOM_Y), r=LEFT_BOTTOM_RADIUS, start=180, end=270),
    (RIGHT_TOP_X, -HALF_HEIGHT),
    s3d.arc(center=(RIGHT_BOTTOM_X, -20), r=CORNER_RADIUS, start=270, end=360),
    (HALF_WIDTH, 20),
    s3d.arc(center=(RIGHT_TOP_X, 20), r=CORNER_RADIUS, start=0, end=90),
])
plate = s3d.extrude("ParametricPlate", profile, THICKNESS)
s3d.at(plate, z=OFFSET)