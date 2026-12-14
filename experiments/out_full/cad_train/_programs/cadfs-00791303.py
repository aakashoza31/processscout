import sand3d as s3d

EXTRUSION_DEPTH = 19.05

# Sketch-measured outline coordinates in millimetres, rounded to 0.01.
profile_points = [
    (28.03, -9.79),
    (-27.06, -9.79),
    s3d.arc(through=(-27.70, -9.52), to=(-27.97, -8.88)),
    s3d.arc(through=(-27.90, -7.92), to=(-27.70, -7.62)),
    (-10.29, 9.79),
    (-8.88, 8.38),
    (-23.60, -6.34),
    s3d.arc(through=(-23.80, -7.33), to=(-22.96, -7.89)),
    (28.03, -7.89),
]
profile = s3d.poly(profile_points)
part = s3d.extrude("ParametricExtrudedProfile", profile, EXTRUSION_DEPTH)
