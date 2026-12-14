import sand3d as s3d

WIDTH_A = 18
UPPER_DROP = 16
LEDGE_X = 13
DIAGONAL_Y = 13.8
LOWER_Y = 23.8
RIGHT_X = 30
TOP_Y = 10
DEPTH = 10
SMALL_FILLET = 1.69
LARGE_FILLET = 5

profile = s3d.poly([
    (-15, 6.9),
    (3, 6.9),
    (3, -9.1),
    (-2, -9.1),
    (-15, -6.9),
    (-15, -16.9),
    (15, -16.9),
    (15, 16.9),
    (-15, 16.9),
], fillet=SMALL_FILLET)
part = s3d.extrude("Part", profile, DEPTH)