import sand3d as s3d

HALF_OUTER_X = 63.5
HALF_OUTER_Y = 42.5
HALF_INNER_X = 36.0
HALF_INNER_Y = 12.5
HALF_ARM_Y = 17.5
A = 11.76
B = 40.53
C = 59.05
D = 67.95
E = 35.85
F = 49.15
PLATE_THICKNESS = 6.0
CHANNEL_DEPTH = 1.0

plate = s3d.extrude("Plate", s3d.poly([
    (-A, -HALF_ARM_Y), (-C, -F), (-D, -E), (-B, -HALF_ARM_Y),
    (-HALF_OUTER_X, -HALF_ARM_Y), (-HALF_OUTER_X, HALF_ARM_Y),
    (-B, HALF_ARM_Y), (-D, E), (-C, F), (-A, HALF_ARM_Y),
    (A, HALF_ARM_Y), (C, F), (D, E), (B, HALF_ARM_Y),
    (HALF_OUTER_X, HALF_ARM_Y), (HALF_OUTER_X, -HALF_ARM_Y),
    (B, -HALF_ARM_Y), (D, -E), (C, -F), (A, -HALF_ARM_Y),
]), PLATE_THICKNESS)
s3d.pocket(plate, s3d.rect(2 * HALF_INNER_X, 2 * HALF_INNER_Y), depth=CHANNEL_DEPTH, on=plate.face("top"))