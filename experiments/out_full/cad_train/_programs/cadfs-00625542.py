import sand3d as s3d

LEFT_X = -15.0
RIGHT_X = 15.0
INNER_X = 10.0
TOP_Y = 15.0
INNER_Y = 10.0
BOTTOM_Y = -15.0
CORNER_RADIUS = 2.5
EXTRUDE_DEPTH = 300.0
EXTRUDE_OFFSET = 25.0

profile = s3d.poly([
    (LEFT_X, TOP_Y),
    (RIGHT_X - CORNER_RADIUS, TOP_Y),
    s3d.arc(center=(RIGHT_X - CORNER_RADIUS, TOP_Y - CORNER_RADIUS), r=CORNER_RADIUS, start=90, end=0),
    (RIGHT_X, BOTTOM_Y),
    (INNER_X, BOTTOM_Y),
    (INNER_X, INNER_Y),
    (LEFT_X, INNER_Y),
])
part = s3d.extrude("L_profile", profile, EXTRUDE_DEPTH)