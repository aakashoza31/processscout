import sand3d as s3d

LEFT_X = -8.64
RIGHT_X = 8.36
BOTTOM_Y = -5.17
TOP_Y = 11.83
ARM_TOP_Y = 6.59
ARM_BOTTOM_Y = 0.0
DEPTH = 4.0
RIGHT_CAP_X = 16.55
RIGHT_CAP_Y = 3.33
LEFT_CAP_X = -16.68
LEFT_CAP_Y = 3.61
CAP_RADIUS = 3.33

part = s3d.extrude("Part", s3d.poly([
    (LEFT_X, TOP_Y),
    (RIGHT_X, TOP_Y),
    (RIGHT_X, ARM_TOP_Y),
    (RIGHT_CAP_X, ARM_TOP_Y),
    s3d.arc(center=(RIGHT_CAP_X, RIGHT_CAP_Y), r=CAP_RADIUS, start=90, end=-90),
    (RIGHT_X, ARM_BOTTOM_Y),
    (RIGHT_X, BOTTOM_Y),
    (LEFT_X, BOTTOM_Y),
    (LEFT_X, ARM_BOTTOM_Y),
    (LEFT_CAP_X, LEFT_CAP_Y - CAP_RADIUS),
    s3d.arc(center=(LEFT_CAP_X, LEFT_CAP_Y), r=CAP_RADIUS, start=-90, end=-270),
    (LEFT_X, ARM_TOP_Y),
]), DEPTH)