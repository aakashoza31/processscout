import sand3d as s3d

EXTRUSION_DEPTH = 25.4

# Centered XY coordinates of the six vertices of the source outline, in source order.
OUTLINE_POINTS = [
    (-39.77, 7.03),
    (-27.56, 32.19),
    (-18.23, -24.28),
    (39.77, 11.10),
    (22.01, -25.53),
    (-22.75, -32.19),
]
profile = s3d.poly(OUTLINE_POINTS)
part = s3d.extrude("ExtrudedProfile", profile, EXTRUSION_DEPTH)