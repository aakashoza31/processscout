import sand3d as s3d

BOTTOM_Z = -27.6
TOP_Z = 46.66
BOTTOM_RADIUS = 26.87

# Radial-height outline coordinates in millimetres, rounded to 0.01 mm from the revolved sketch.
PROFILE_POINTS = [
    (0, 0),
    (BOTTOM_RADIUS, 0),
    (37.46, 18.00),
    (45.27, 53.87),
    (45.885, 53.90),
    (45.27, 53.91),
    (44.21, 74.25),
    (0, 74.25),
]
s3d.revolve("RevolvedProfile", s3d.poly(PROFILE_POINTS))