import sand3d as s3d

DEPTH = 152.4

# PROFILE_POINTS are the recovered sketch boundary coordinates, centred on the bounding box.
PROFILE_POINTS = [
    (25.42, 28.60),
    (25.42, 19.06),
    (12.19, 19.06),
    (-15.89, -13.10),
    (-15.89, -28.60),
    (-25.42, -28.60),
    (-25.42, -9.53),
    (7.87, 28.60),
]
profile = s3d.poly(PROFILE_POINTS)
part = s3d.extrude("ExtrudedProfile", profile, DEPTH)