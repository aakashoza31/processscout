import sand3d as s3d
OUTER_RADIUS = 46.86
HEIGHT = 47.91
# PROFILE is the source's fitted radial-versus-axial spline sample list, rounded to 0.01 mm.
PROFILE = [(0.00, 0.00), (3.49, 4.29), (9.45, 10.38), (14.71, 15.50), (19.69, 20.77), (24.27, 24.92), (30.64, 31.43), (38.53, 39.74), (41.72, 42.51), (45.04, 45.70), (OUTER_RADIUS, HEIGHT), (OUTER_RADIUS, 0.00)]
body = s3d.revolve("RevolvedProfile", PROFILE)
s3d.transform(body, rx=-90, y=-HEIGHT / 2, z=OUTER_RADIUS)