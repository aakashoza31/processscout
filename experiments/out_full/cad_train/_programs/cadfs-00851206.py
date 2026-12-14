import sand3d as s3d

LEFT_X = -14.62
RIGHT_X = -3.62
BASE_Y = 1.81
SIDE_TOP_Y = 6.81
TOP_Y = 11.81
LEFT_ARC_TOP_X = -9.62
RIGHT_ARC_TOP_X = -8.62
ARC_RADIUS = 5.0
HOLE_X = -9.2
HOLE_Y = 6.57
HOLE_RADIUS = 1.5
EXTRUSION_OFFSET = 25.0
EXTRUSION_DEPTH = 16.0

profile = s3d.poly([
    (LEFT_X, BASE_Y),
    (RIGHT_X, BASE_Y),
    (RIGHT_X, SIDE_TOP_Y),
    s3d.arc(center=(RIGHT_ARC_TOP_X, SIDE_TOP_Y), r=ARC_RADIUS, start=0, end=90),
    (LEFT_ARC_TOP_X, TOP_Y),
    s3d.arc(center=(LEFT_ARC_TOP_X, SIDE_TOP_Y), r=ARC_RADIUS, start=90, end=180),
])
body = s3d.extrude("Body", profile, EXTRUSION_DEPTH)
s3d.hole(body, HOLE_RADIUS * 2, on=(HOLE_X, HOLE_Y))
s3d.at(body, x=-(LEFT_X + RIGHT_X) / 2, y=-(BASE_Y + TOP_Y) / 2)
