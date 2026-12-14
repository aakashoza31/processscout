import sand3d as s3d

HALF_WIDTH = 55
SIDE_END = 100
PLATE_THICKNESS = 10
HOLE_RADIUS = 6
HOLE_X = -25
HOLE_Y = 52.5

# Measured vertices of each jagged sketch edge, rounded to 0.01 mm and centred in Y.
lower_edge = [
    (-55, -95.17), (-42.33, -121.35), (-30.67, -87.67),
    (-22.48, -104.61), (-16.33, -101.63), (4.81, -145.30),
    (18.94, -119.71), (26.32, -95.17), (34.81, -125.19),
    (51.68, -131.35), (55, -95.17),
]
upper_edge = [
    (55, 104.83), (51.68, 113.26), (40.09, 104.83),
    (35.73, 123.77), (26.93, 95.02), (-4.74, 145.30),
    (-7.62, 104.83), (-16.33, 113.26), (-25.11, 95.02),
    (-38.31, 133.21), (-55, 104.83),
]
plate = s3d.extrude("Plate", s3d.poly(lower_edge + upper_edge), PLATE_THICKNESS)
s3d.hole(plate, HOLE_RADIUS * 2, on=(HOLE_X, HOLE_Y - 4.83))