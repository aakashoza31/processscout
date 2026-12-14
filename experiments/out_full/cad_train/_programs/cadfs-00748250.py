import sand3d as s3d

HALF_WIDTH = 209.55
HALF_HEIGHT = 101.6
PLATE_DEPTH = 12.7
INNER_HALF_WIDTH = 191.77
BOTTOM_LEVEL = -101.6
DEEP_LEVEL = -111.76
SIDE_LOW_LEVEL = -109.22
Y_CENTER = 5.08

right_a = s3d.spline([
    (199.39, 95.25), (194.31, 93.98), (191.77, 90.17),
    (194.31, 44.45), (196.85, 6.35), (191.77, -63.5),
])
right_b = s3d.spline([
    (191.77, -63.5), (199.39, -101.6), (191.77, -109.22),
    (140.97, -101.6), (90.17, -109.22), (25.4, -101.6),
    (0.0, -111.76),
])
left_a = s3d.spline([
    (0.0, -111.76), (-25.4, -101.6), (-90.17, -109.22),
    (-140.97, -101.6), (-191.77, -109.22), (-199.39, -101.6),
])
left_b = s3d.spline([
    (-199.39, -101.6), (-191.77, -63.5), (-196.85, 6.35),
    (-194.31, 44.45), (-191.77, 90.17), (-194.31, 93.98),
    (-199.39, 95.25),
])
profile = s3d.poly([
    (-HALF_WIDTH, HALF_HEIGHT), (HALF_WIDTH, HALF_HEIGHT),
    (199.39, 95.25), right_a, right_b, left_a, left_b,
    (-HALF_WIDTH, HALF_HEIGHT),
])
plate = s3d.extrude("Gymnastics_Plate", profile, PLATE_DEPTH)
plate = s3d.at(plate, y=Y_CENTER)