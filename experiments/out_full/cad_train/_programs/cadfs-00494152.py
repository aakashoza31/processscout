import sand3d as s3d

EXTRUSION_DEPTH = 25

# Rounded measured vertices of the pentagonal outline, in source order.
PROFILE_POINTS = [
    (2.58, -12.48),
    (-25.56, -7.04),
    (-29.09, 21.41),
    (-3.12, 33.55),
    (16.45, 12.61),
]

profile = s3d.poly(PROFILE_POINTS)
solid = s3d.extrude("PentagonalExtrusion", profile, EXTRUSION_DEPTH)
s3d.at(solid, x=6.32, y=-10.535)
