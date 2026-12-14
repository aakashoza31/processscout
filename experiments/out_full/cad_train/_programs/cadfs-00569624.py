import sand3d as s3d

PLATE_WIDTH = 70.0
PLATE_HEIGHT = 50.0
PLATE_THICKNESS = 3.0
RECT_WIDTH = 8.0
RECT_HEIGHT = 3.0
RECT_SPACING = 26.0
RECT_CENTER_Y = 20.5
CENTER_ARC_RADIUS = 3.5
SIDE_ARC_RADIUS = 1.75
SIDE_ARC_CENTER_X = 15.75
TIP_X = 16.1875
TIP_Y = 1.49
CENTER_JOIN_Y = 3.53

plate = s3d.box("Plate", PLATE_WIDTH, PLATE_HEIGHT, PLATE_THICKNESS)
s3d.pocket(plate, s3d.rect(RECT_WIDTH, RECT_HEIGHT), depth=PLATE_THICKNESS, on=s3d.grid(2, 1, RECT_SPACING, on=plate.face("top")).move(y=RECT_CENTER_Y))
opening = s3d.poly([
    (-TIP_X, TIP_Y),
    s3d.arc(center=(-SIDE_ARC_CENTER_X, 0), r=SIDE_ARC_RADIUS, start=139.6, end=220.4),
    (0, -CENTER_JOIN_Y),
    s3d.arc(center=(SIDE_ARC_CENTER_X, 0), r=SIDE_ARC_RADIUS, start=319.6, end=400.4),
    (TIP_X, TIP_Y),
    s3d.arc(center=(0, 0), r=CENTER_ARC_RADIUS, start=23.6, end=156.4),
])
s3d.pocket(plate, opening, depth=PLATE_THICKNESS)
