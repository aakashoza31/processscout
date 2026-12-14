import sand3d as s3d
X_LEFT_INNER = -51.67
X_RIGHT = 201.22
Y_LOWER = -61.88
Y_UPPER = -50.88
EXTRUSION_DEPTH = 416.0
# Rounded-to-0.01 guide points and outer corners for the cross-section boundary.
BOUNDARY_POINTS = [
    (-146.93, -14.85),
    (-104.79, -49.48),
    (-138.22, -8.14),
    (-99.93, -39.61),
    (-201.22, 55.13),
    (-192.53, 61.88),
]
ARC2_START, ARC2_MID, ARC3_START, ARC3_MID, OUTER_LOWER, OUTER_UPPER = BOUNDARY_POINTS
PROFILE = s3d.poly([
    (X_LEFT_INNER, Y_UPPER),
    (X_RIGHT, Y_UPPER),
    (X_RIGHT, Y_LOWER),
    (X_LEFT_INNER, Y_LOWER),
    s3d.arc(through=ARC2_MID, to=ARC2_START),
    OUTER_LOWER,
    OUTER_UPPER,
    s3d.arc(through=ARC3_START, to=(X_LEFT_INNER, Y_UPPER)),
])
SOLID = s3d.extrude("ParametricExtrudedSolid", PROFILE, EXTRUSION_DEPTH)