import sand3d as s3d

AXIS_X = 15.49

# Revolve-profile control points in millimetres, transformed from the source sketch and rounded to 0.01.
profile_points = [
    (44.56, 21.20),
    (31.81, -1.00),
    (15.49, 20.04),
    (8.03, 7.34),
    (1.83, 11.98),
    (8.59, 23.78),
    (15.49, 26.89),
    (25.59, 18.41),
    (29.89, 11.15),
    (37.32, 13.19),
]
profile = s3d.spline(profile_points, closed=True)
s3d.revolve("RevolvedProfile", profile)