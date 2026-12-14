import sand3d as s3d

X_LEFT = -2.0
X_RIGHT = 42.0
Y_BOTTOM = -2.0
Y_TOP = 21.33
ARC_CENTER_Y = 9.17
ARC_RADIUS = 8.0
CORNER_RADIUS = 4.0
HOLE_RADIUS = 3.0
HOLE_X = -5.0
PLATE_THICKNESS = 4.0

X_MID = (X_LEFT + X_RIGHT) / 2
Y_MID = (Y_BOTTOM + Y_TOP) / 2
LEFT = X_LEFT - X_MID
RIGHT = X_RIGHT - X_MID
BOTTOM = Y_BOTTOM - Y_MID
TOP = Y_TOP - Y_MID
BULGE_Y = ARC_CENTER_Y - Y_MID
outline = s3d.poly([
    (LEFT, BOTTOM),
    (RIGHT - CORNER_RADIUS, BOTTOM),
    s3d.arc(center=(RIGHT - CORNER_RADIUS, BOTTOM + CORNER_RADIUS), r=CORNER_RADIUS, start=-90, end=0),
    (RIGHT, TOP - CORNER_RADIUS),
    s3d.arc(center=(RIGHT - CORNER_RADIUS, TOP - CORNER_RADIUS), r=CORNER_RADIUS, start=0, end=90),
    (LEFT, TOP),
    (LEFT, BULGE_Y + ARC_RADIUS / 2),
    s3d.arc(center=(LEFT + 6.0, BULGE_Y), r=ARC_RADIUS / 2, start=60, end=120),
    (LEFT, BOTTOM),
])
plate = s3d.extrude("Plate", outline, PLATE_THICKNESS)