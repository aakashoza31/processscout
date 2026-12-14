import sand3d as s3d

SIDE = 76.2
CORNER_RADIUS = 12.7
DEPTH = 12.7
OPENING_BOTTOM = 19.05
OPENING_LEFT_X = 13.97
OPENING_LEFT_Y = 29.21
OPENING_RIGHT_X = 62.23
OPENING_RIGHT_Y = 29.21
OPENING_TOP_LEFT_X = 33.02
OPENING_TOP_RIGHT_X = 43.18
OPENING_TOP_Y = 54.61
OPENING_ARC_MID_Y = 57.15
OPENING_ARC_MID_X = 38.1

plate = s3d.extrude("Part", s3d.rect(SIDE, SIDE, r=CORNER_RADIUS), DEPTH)
s3d.hole(plate, 0.01, on=(0, 0))
opening = s3d.extrude("opening tool", s3d.poly([
    (OPENING_LEFT_X, OPENING_LEFT_Y),
    s3d.arc(center=(19.05, 25.4), r=6.35, start=174.6, end=270),
    (SIDE - OPENING_BOTTOM, OPENING_BOTTOM),
    s3d.arc(center=(57.15, 25.4), r=6.35, start=270, end=365.4),
    (OPENING_TOP_RIGHT_X, OPENING_TOP_Y),
    s3d.arc(center=(38.1, 50.8), r=6.35, start=53.13, end=126.87),
]), DEPTH)
s3d.cut(plate, s3d.at(opening, x=-SIDE/2, y=-SIDE/2))