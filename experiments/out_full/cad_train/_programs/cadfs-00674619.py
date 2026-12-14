import sand3d as s3d

OUTER_RADIUS = 2.5
INNER_RADIUS = 0.5
OUTER_START_HEIGHT = 12.56
BOTTOM_HEIGHT = -27.5
TOP_HEIGHT = 47.56

# Rounded-to-0.01 radius/height samples describing the source sketch's fitted shoulder curve.
SHOULDER_PROFILE = [
    (2.50, 12.56 - BOTTOM_HEIGHT),
    (2.22, 21.09 - BOTTOM_HEIGHT),
    (1.53, 30.92 - BOTTOM_HEIGHT),
    (1.16, 40.59 - BOTTOM_HEIGHT),
    (1.00, 46.59 - BOTTOM_HEIGHT),
    (0.92, 47.22 - BOTTOM_HEIGHT),
    (INNER_RADIUS, TOP_HEIGHT - BOTTOM_HEIGHT),
]

profile = s3d.poly([
    (OUTER_RADIUS, 0),
    (OUTER_RADIUS, OUTER_START_HEIGHT - BOTTOM_HEIGHT),
    s3d.spline(SHOULDER_PROFILE),
    (INNER_RADIUS, 0),
])
part = s3d.revolve("RevolvedSplinePart", profile)