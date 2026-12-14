import sand3d as s3d

OUTER_RADIUS = 82.6844
THICKNESS = 25.0
CURVE_RESOLUTION = 32

plate = s3d.extrude("Extruded profile", s3d.circle(OUTER_RADIUS * 2), THICKNESS)
# Rounded millimetre coordinates trace the right lower curved opening.
right_lower_outline = [(28.73, -57.61), (54.72, -33.86), (64.36, 0.00), (63.82, 8.33), (62.22, 16.52)]
s3d.cut(plate, s3d.extrude("right lower opening", s3d.poly(right_lower_outline), THICKNESS))
# Rounded millimetre coordinates trace the lower central opening.
bottom_outline = [(-17.80, -61.86), (-8.99, -63.74), (0.00, -64.36), (8.98, -63.73), (17.78, -61.87), (0, -22.38)]
s3d.cut(plate, s3d.extrude("bottom opening", s3d.poly(bottom_outline), THICKNESS))
# Rounded millimetre coordinates trace the left lower curved opening.
left_lower_outline = [(-62.18, 16.66), (-63.82, 8.40), (-64.36, 0.00), (-54.73, -33.87), (-28.73, -57.61)]
s3d.cut(plate, s3d.extrude("left lower opening", s3d.poly(left_lower_outline), THICKNESS))
# The source W opening is divided at its central waist into overlapping halves.
right_w_outline = [(34.55, 54.31), (10.92, 1.73), (0, 1.73), (0, -2.26), (10.85, -2.26), (22.30, -27.73), (51.98, 37.95), (44.03, 46.94)]
left_w_outline = [(0, 1.73), (-10.85, 1.73), (-34.55, 54.31), (-44.00, 46.97), (-51.94, 38.01), (-22.30, -27.73), (-10.85, -2.26), (0, -2.26)]
s3d.cut(plate, s3d.extrude("right W half", s3d.poly(right_w_outline), THICKNESS))
s3d.cut(plate, s3d.extrude("left W half", s3d.poly(left_w_outline), THICKNESS))
# Rounded millimetre coordinates trace the upper pointed opening.
top_outline = [(-18.10, 61.78), (0, 21.70), (18.08, 61.78), (9.13, 63.71), (0, 64.36), (-9.14, 63.71)]
s3d.cut(plate, s3d.extrude("top opening", s3d.poly(top_outline), THICKNESS))