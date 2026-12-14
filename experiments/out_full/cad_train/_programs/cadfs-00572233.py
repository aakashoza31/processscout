import sand3d as s3d

DEPTH = 50.8

# Measured vertices of the asymmetric ten-point sketch, rounded to 0.01 mm.
PROFILE_POINTS = [
    (0, 0),
    (8.85, 21.38),
    (17.71, 0),
    (35.08, -5.51),
    (19.88, -12.70),
    (29.90, -25.89),
    (9.52, -12.70),
    (-3.17, -25.22),
    (0, -9.19),
    (-15.49, -6.12),
]
profile = s3d.poly(PROFILE_POINTS)
part = s3d.extrude("ExtrudedProfile", profile, DEPTH, both=True)
s3d.at(part, x=-9.795, y=2.255, z=DEPTH / 2)