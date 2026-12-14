import sand3d as s3d

CORNER_RADIUS = 12.7
PLATE_THICKNESS = 4
LARGE_HOLE_RADIUS = 4.12
SMALL_HOLE_RADIUS = 2.55
TOP_Y = 101.1
BOTTOM_Y = -96.9
LEFT_X = -77
RIGHT_X = 71
STEP_X = -17
LEFT_TANGENT_X = -64.3
RIGHT_TANGENT_X = 58.3
TOP_LEFT_TANGENT_Y = 88.4
TOP_RIGHT_TANGENT_Y = 88.4
BOTTOM_TANGENT_Y = -84.2
STEP_BOTTOM_Y = 51.1

# Tangent outline coordinates shifted by the XY bounding-box centre, rounded to 0.01 mm.
OUTLINE = [
    (-14, 53.19), (-61.3, 53.19),
    s3d.arc(center=(-61.3, 40.49), r=CORNER_RADIUS, start=90, end=180),
    (-74, -86.3),
    s3d.arc(center=(-61.3, -86.3), r=CORNER_RADIUS, start=180, end=270),
    (61.3, -99),
    s3d.arc(center=(61.3, -86.3), r=CORNER_RADIUS, start=270, end=360),
    (74, 86.3),
    s3d.arc(center=(61.3, 86.3), r=CORNER_RADIUS, start=0, end=90),
    (-1.3, 99),
    s3d.arc(center=(-14, 86.3), r=CORNER_RADIUS, start=0, end=90),
    (-14, 53.19)
]
# Through-hole centres, shifted into the same centred coordinate system and rounded to 0.01 mm.
LARGE_HOLE_CENTRES = [(-49.45, -42.75), (22.18, -40.47), (3, 82)]
SMALL_HOLE_CENTRES = [(-51, -76), (27.5, -76), (-50.5, 36.5), (-50.5, -20), (44, 64), (50.5, -17.75)]

plate = s3d.extrude("Plate", s3d.poly(OUTLINE), PLATE_THICKNESS)
s3d.hole(plate, 2 * LARGE_HOLE_RADIUS, on=LARGE_HOLE_CENTRES)
s3d.hole(plate, 2 * SMALL_HOLE_RADIUS, on=SMALL_HOLE_CENTRES)